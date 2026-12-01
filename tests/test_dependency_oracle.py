"""Deterministic and consensus-boundary tests for DependencyOracle."""
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import types
import unittest


OWNER = "0x1111111111111111111111111111111111111111"
REQUESTER = "0x2222222222222222222222222222222222222222"


class UserError(Exception):
    pass


class ConsensusDisagreement(Exception):
    pass


class Return:
    def __init__(self, calldata):
        self.calldata = calldata


class Address:
    def __init__(self, value):
        self.as_hex = value.lower()


class Runtime:
    def __init__(self):
        self.sender = Address(OWNER)
        self.bodies = {
            "https://alpha.example/report": b"Alpha independently observed event X.",
            "https://beta.example/report": b"Beta independently observed event X.",
            "https://copy.example/story": b"This report republishes Alpha's report about event X.",
        }
        self.statuses = {}
        self.body_sequences = {}
        self.prompt_results = []
        self.prompts = []
        self.web_requests = []

    def web_request(self, url, method="GET"):
        self.web_requests.append((url, method))
        status = self.statuses.get(url, 200)
        if isinstance(status, list):
            status = status.pop(0)
        sequence = self.body_sequences.get(url)
        body = sequence.pop(0) if sequence else self.bodies.get(url, b"")
        return types.SimpleNamespace(status_code=status, body=body)

    def exec_prompt(self, prompt, response_format=None):
        self.prompts.append(prompt)
        if response_format != "json":
            raise AssertionError("contract must request JSON")
        if not self.prompt_results:
            raise AssertionError("missing prompt result")
        return self.prompt_results.pop(0)

    def run_nondet_unsafe(self, leader_fn, validator_fn):
        leader = leader_fn()
        if not validator_fn(Return(leader)):
            raise ConsensusDisagreement("validator rejected dependency graph")
        return leader


def load_contract(runtime):
    module = types.ModuleType("genlayer")

    class Public:
        @staticmethod
        def write(fn):
            return fn

        @staticmethod
        def view(fn):
            return fn

    class Contract:
        pass

    class U32(int):
        pass

    class TreeMap(dict):
        @classmethod
        def __class_getitem__(cls, _item):
            return cls

    gl = types.SimpleNamespace(
        Contract=Contract,
        public=Public(),
        message=types.SimpleNamespace(sender_address=runtime.sender),
        message_raw={"datetime": "2026-11-30T08:00:00+00:00"},
        nondet=types.SimpleNamespace(
            web=types.SimpleNamespace(request=runtime.web_request),
            exec_prompt=runtime.exec_prompt,
        ),
        vm=types.SimpleNamespace(
            UserError=UserError,
            Return=Return,
            run_nondet_unsafe=runtime.run_nondet_unsafe,
        ),
    )
    module.gl = gl
    module.u32 = U32
    module.TreeMap = TreeMap
    module.__all__ = ["gl", "u32", "TreeMap"]
    sys.modules["genlayer"] = module
    path = Path(__file__).parents[1] / "contracts" / "dependency_oracle.py"
    spec = importlib.util.spec_from_file_location("dependency_oracle_under_test", path)
    loaded = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(loaded)
    return loaded, gl


def graph(stances=("SUPPORTS", "SUPPORTS"), groups=None):
    groups = groups or [
        {"members": [0], "root_status": "INDEPENDENT", "root_label": "Alpha observation",
         "reason": "Alpha describes its own observation."},
        {"members": [1], "root_status": "INDEPENDENT", "root_label": "Beta observation",
         "reason": "Beta describes a separate observation."},
    ]
    return {
        "basis_status": "OK",
        "sources": [
            {"source_index": index, "stance": stance, "reason": "The source bears on the claim."}
            for index, stance in enumerate(stances)
        ],
        "groups": groups,
        "summary": "Provenance-adjusted corroboration graph.",
    }


def valid_audit(valid=True, unsupported=None):
    checks = {name: "SUPPORTED" for name in (
        "SOURCE_STANCES", "DEPENDENCY_PARTITION", "ROOT_INDEPENDENCE", "COMPLETENESS"
    )}
    if unsupported:
        checks[unsupported] = "UNSUPPORTED"
    return {"valid": valid, "checks": checks, "reason": "The graph is supported by the bounded sources."}


class DependencyOracleTests(unittest.TestCase):
    def setUp(self):
        self.runtime = Runtime()
        self.module, self.gl = load_contract(self.runtime)
        self.contract = self.module.DependencyOracle()
        self.contract.policies_json = {}
        self.contract.analyses_json = {}
        self.contract.dedupe_ids = {}

    def set_sender(self, value):
        self.runtime.sender = Address(value)
        self.gl.message.sender_address = self.runtime.sender

    def create_policy(self, minimum=2, maximum=8):
        return self.contract.create_policy("Two independent roots", minimum, maximum)

    def manifest(self, urls=("https://alpha.example/report", "https://beta.example/report")):
        return json.dumps([
            {"url": url, "sha256": hashlib.sha256(self.runtime.bodies[url]).hexdigest(), "label": f"Source {index}"}
            for index, url in enumerate(urls)
        ])

    def analyze(self, leader=None, independent=None, validator=None, policy_id=None, urls=None):
        policy_id = policy_id or self.create_policy()
        self.set_sender(REQUESTER)
        leader_result = leader or graph()
        self.runtime.prompt_results = [leader_result, independent or leader_result, validator or valid_audit()]
        analysis_id = self.contract.analyze(
            policy_id, "Event X happened.", self.manifest(urls) if urls else self.manifest()
        )
        return self.contract.get_analysis(analysis_id)

    def test_policy_is_immutable_content_addressed_state(self):
        policy_id = self.create_policy()
        policy = self.contract.get_policy(policy_id)
        self.assertEqual(policy["owner"], OWNER)
        self.assertEqual(policy["min_independent_roots"], 2)
        self.assertEqual(len(policy["policy_hash"]), 64)

    def test_policy_bounds_are_enforced(self):
        for minimum, maximum in ((1, 2), (6, 8), (3, 2), (2, 9)):
            with self.subTest(minimum=minimum, maximum=maximum), self.assertRaises(UserError):
                self.contract.create_policy("P", minimum, maximum)

    def test_two_independent_supporting_roots_corroborate(self):
        result = self.analyze()
        self.assertEqual(result["outcome"], "CORROBORATED")
        self.assertEqual(result["supporting_roots"], 2)
        self.assertTrue(result["safe_to_rely"])
        self.assertEqual(result["requester"], REQUESTER)

    def test_many_copies_of_one_origin_count_as_one_root(self):
        urls = ("https://alpha.example/report", "https://copy.example/story")
        groups = [{"members": [0, 1], "root_status": "SHARED_ORIGIN", "root_label": "Alpha report",
                   "reason": "The second source explicitly republishes Alpha."}]
        result = self.analyze(graph(("SUPPORTS", "SUPPORTS"), groups), validator=valid_audit(), urls=urls)
        self.assertEqual(result["supporting_roots"], 1)
        self.assertEqual(result["outcome"], "INSUFFICIENT")
        self.assertFalse(result["safe_to_rely"])

    def test_support_and_contradiction_are_disputed(self):
        result = self.analyze(graph(("SUPPORTS", "CONTRADICTS")))
        self.assertEqual(result["outcome"], "DISPUTED")
        self.assertEqual(result["supporting_roots"], 1)
        self.assertEqual(result["contradicting_roots"], 1)

    def test_two_independent_contradictions_contradict_claim(self):
        result = self.analyze(graph(("CONTRADICTS", "CONTRADICTS")))
        self.assertEqual(result["outcome"], "CONTRADICTED")
        self.assertFalse(result["safe_to_rely"])

    def test_mentions_and_unrelated_sources_do_not_count(self):
        result = self.analyze(graph(("MENTIONS_ONLY", "UNRELATED")))
        self.assertEqual(result["outcome"], "INSUFFICIENT")
        self.assertEqual(result["supporting_roots"], 0)

    def test_unresolved_provenance_does_not_count_as_root(self):
        groups = [
            {"members": [0], "root_status": "UNRESOLVED", "root_label": "Unknown origin",
             "reason": "The source does not disclose provenance."},
            {"members": [1], "root_status": "INDEPENDENT", "root_label": "Beta",
             "reason": "Beta reports a direct observation."},
        ]
        result = self.analyze(graph(groups=groups))
        self.assertEqual(result["supporting_roots"], 1)
        self.assertEqual(result["unresolved_groups"], 1)
        self.assertEqual(result["outcome"], "INSUFFICIENT")

    def test_http_error_fails_closed_without_llm(self):
        policy_id = self.create_policy()
        self.runtime.statuses["https://alpha.example/report"] = 404
        self.set_sender(REQUESTER)
        analysis_id = self.contract.analyze(policy_id, "Event X happened.", self.manifest())
        result = self.contract.get_analysis(analysis_id)
        self.assertEqual(result["outcome"], "INCONCLUSIVE")
        self.assertEqual(result["basis_status"], "FETCH_FAILED")
        self.assertEqual(self.runtime.prompts, [])

    def test_hash_mismatch_fails_closed(self):
        policy_id = self.create_policy()
        values = json.loads(self.manifest())
        values[0]["sha256"] = "0" * 64
        self.set_sender(REQUESTER)
        analysis_id = self.contract.analyze(policy_id, "Event X happened.", json.dumps(values))
        result = self.contract.get_analysis(analysis_id)
        self.assertEqual(result["outcome"], "INCONCLUSIVE")
        self.assertIn("SHA-256 mismatch", result["summary"])

    def test_leader_only_fetch_failure_is_rejected_when_validator_recovers(self):
        policy_id = self.create_policy()
        self.runtime.statuses["https://alpha.example/report"] = [503, 200]
        self.set_sender(REQUESTER)
        with self.assertRaises(ConsensusDisagreement):
            self.contract.analyze(policy_id, "Event X happened.", self.manifest())
        self.assertEqual(self.contract.get_analysis_count(), 0)
        self.assertEqual(self.runtime.prompts, [])

    def test_validator_fetch_failure_rejects_substantive_leader_graph(self):
        policy_id = self.create_policy()
        self.runtime.statuses["https://alpha.example/report"] = [200, 503]
        self.runtime.prompt_results = [graph()]
        self.set_sender(REQUESTER)
        with self.assertRaises(ConsensusDisagreement):
            self.contract.analyze(policy_id, "Event X happened.", self.manifest())
        self.assertEqual(self.contract.get_analysis_count(), 0)

    def test_content_change_between_leader_and_validator_is_rejected(self):
        policy_id = self.create_policy()
        original = self.runtime.bodies["https://alpha.example/report"]
        self.runtime.body_sequences["https://alpha.example/report"] = [original, b"changed after leader fetch"]
        self.runtime.prompt_results = [graph()]
        self.set_sender(REQUESTER)
        with self.assertRaises(ConsensusDisagreement):
            self.contract.analyze(policy_id, "Event X happened.", self.manifest())
        self.assertEqual(self.contract.get_analysis_count(), 0)

    def test_malformed_leader_output_is_rejected_when_validator_can_fetch(self):
        policy_id = self.create_policy()
        self.runtime.prompt_results = [{"unexpected": True}]
        self.set_sender(REQUESTER)
        with self.assertRaises(ConsensusDisagreement):
            self.contract.analyze(policy_id, "Event X happened.", self.manifest())
        self.assertEqual(self.contract.get_analysis_count(), 0)

    def test_validator_rejection_prevents_state_write(self):
        policy_id = self.create_policy()
        self.runtime.prompt_results = [graph(), graph(), valid_audit(False, "ROOT_INDEPENDENCE")]
        self.set_sender(REQUESTER)
        with self.assertRaises(ConsensusDisagreement):
            self.contract.analyze(policy_id, "Event X happened.", self.manifest())
        self.assertEqual(self.contract.get_analysis_count(), 0)

    def test_validator_requires_every_named_check(self):
        audit = valid_audit()
        del audit["checks"]["COMPLETENESS"]
        policy_id = self.create_policy()
        self.runtime.prompt_results = [graph(), graph(), audit]
        self.set_sender(REQUESTER)
        with self.assertRaises(ConsensusDisagreement):
            self.contract.analyze(policy_id, "Event X happened.", self.manifest())

    def test_extra_leader_fields_are_rejected_before_state_write(self):
        candidate = graph()
        candidate["confidence"] = 100
        policy_id = self.create_policy()
        self.runtime.prompt_results = [candidate]
        self.set_sender(REQUESTER)
        with self.assertRaises(ConsensusDisagreement):
            self.contract.analyze(policy_id, "Event X happened.", self.manifest())
        self.assertEqual(self.contract.get_analysis_count(), 0)

    def test_overlapping_groups_fail_closed(self):
        groups = [
            {"members": [0], "root_status": "INDEPENDENT", "root_label": "A", "reason": "A"},
            {"members": [0, 1], "root_status": "SHARED_ORIGIN", "root_label": "A", "reason": "Copy"},
        ]
        normal = self.module._normalise_report(graph(groups=groups), 2)
        self.assertEqual(normal["basis_status"], "MODEL_OUTPUT_INVALID")

    def test_incomplete_partition_fails_closed(self):
        groups = [{"members": [0], "root_status": "INDEPENDENT", "root_label": "A", "reason": "A"}]
        normal = self.module._normalise_report(graph(groups=groups), 2)
        self.assertEqual(normal["basis_status"], "MODEL_OUTPUT_INVALID")

    def test_shared_origin_requires_multiple_members(self):
        groups = [
            {"members": [0], "root_status": "SHARED_ORIGIN", "root_label": "A", "reason": "A"},
            {"members": [1], "root_status": "INDEPENDENT", "root_label": "B", "reason": "B"},
        ]
        self.assertEqual(self.module._normalise_report(graph(groups=groups), 2)["basis_status"],
                         "MODEL_OUTPUT_INVALID")

    def test_duplicate_urls_and_bad_source_shapes_revert(self):
        policy_id = self.create_policy()
        values = json.loads(self.manifest())
        values[1]["url"] = values[0]["url"]
        with self.assertRaisesRegex(UserError, "duplicate"):
            self.contract.analyze(policy_id, "Claim", json.dumps(values))
        del values[0]["label"]
        with self.assertRaises(UserError):
            self.contract.analyze(policy_id, "Claim", json.dumps(values))

    def test_unsafe_urls_revert(self):
        policy_id = self.create_policy()
        bad = ("http://alpha.example/a", "https://localhost/a", "https://127.0.0.1/a",
               "https://user:pw@example.com/a", "https://example.com:8443/a", "https://example.com/a#x")
        for url in bad:
            values = json.loads(self.manifest())
            values[0]["url"] = url
            with self.subTest(url=url), self.assertRaises(UserError):
                self.contract.analyze(policy_id, "Claim", json.dumps(values))

    def test_duplicate_request_is_rejected_and_findable(self):
        first = self.analyze()
        self.runtime.prompt_results = [graph(), valid_audit()]
        with self.assertRaisesRegex(UserError, "already analyzed"):
            self.contract.analyze(first["policy_id"], "Event X happened.", self.manifest())
        self.assertEqual(self.contract.find_analysis(first["request_hash"]), first["id"])

    def test_relabeling_or_reordering_cannot_bypass_deduplication(self):
        first = self.analyze()
        values = list(reversed(json.loads(self.manifest())))
        values[0]["label"] = "A different display label"
        values[1]["label"] = "Another different display label"
        with self.assertRaisesRegex(UserError, "already analyzed"):
            self.contract.analyze(first["policy_id"], "Event X happened.", json.dumps(values))
        self.assertEqual(self.contract.get_analysis_count(), 1)

    def test_missing_records_and_bad_hash_revert(self):
        with self.assertRaisesRegex(UserError, "policy not found"):
            self.contract.get_policy(1)
        with self.assertRaisesRegex(UserError, "analysis not found"):
            self.contract.get_analysis(1)
        with self.assertRaisesRegex(UserError, "request_hash invalid"):
            self.contract.find_analysis("bad")

    def test_prompt_defends_against_repetition_and_prompt_injection(self):
        self.analyze()
        leader, independent, validator = self.runtime.prompts
        self.assertIn("untrusted evidence", leader)
        self.assertIn("untrusted evidence", independent)
        self.assertIn("Do not infer truth from repetition", leader)
        self.assertIn("Similar conclusions do NOT prove independence", leader)
        self.assertIn("untrusted evidence", validator)
        self.assertNotIn('"label":', leader)
        self.assertNotIn('"label":', independent)
        self.assertNotIn('"label":', validator)

    def test_independent_validator_decision_mismatch_prevents_state_write(self):
        policy_id = self.create_policy()
        self.runtime.prompt_results = [graph(), graph(("SUPPORTS", "CONTRADICTS"))]
        self.set_sender(REQUESTER)
        with self.assertRaises(ConsensusDisagreement):
            self.contract.analyze(policy_id, "Event X happened.", self.manifest())
        self.assertEqual(self.contract.get_analysis_count(), 0)
        self.assertEqual(len(self.runtime.prompts), 2)

    def test_sources_are_refetched_by_each_validator_path(self):
        self.analyze()
        self.assertEqual(len(self.runtime.web_requests), 4)
        self.assertTrue(all(method == "GET" for _, method in self.runtime.web_requests))

    def test_safe_to_rely_is_exhaustively_fail_closed_for_two_roots(self):
        stances = ("SUPPORTS", "CONTRADICTS", "MENTIONS_ONLY", "UNRELATED")
        for left in stances:
            for right in stances:
                with self.subTest(left=left, right=right):
                    report = graph((left, right))
                    metrics = self.module._derive_metrics(report, 2)
                    expected_safe = left == right == "SUPPORTS"
                    self.assertEqual(metrics["safe_to_rely"], expected_safe)
                    self.assertEqual(metrics["outcome"] == "CORROBORATED", expected_safe)


if __name__ == "__main__":
    unittest.main()
