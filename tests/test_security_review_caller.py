#!/usr/bin/env python3
"""Cover the wiring of the pull request security review caller."""
import re
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CALLER = ROOT / ".github" / "workflows" / "security-review-pr.yml"
WRAPPER = "abuzucom/agents-personas/.github/workflows/foucault-security-review.yml"
COMMIT = re.compile(r"[0-9a-f]{40}")
WRAPPER_PERMISSIONS = {
    "checks": "write",
    "contents": "read",
    "pull-requests": "write",
}


class SecurityReviewCallerTest(unittest.TestCase):
    """The caller loads the reviewer from one pinned public commit."""

    @classmethod
    def setUpClass(cls) -> None:
        """Parse the caller once. YAML reads a bare `on` key as true."""
        cls.workflow = yaml.safe_load(CALLER.read_text(encoding="utf-8"))
        cls.review = cls.workflow["jobs"]["review"]

    def test_review_loads_the_agents_personas_wrapper(self) -> None:
        """A missing source repository stops the review before a verdict."""
        source, _, pin = self.review["uses"].partition("@")
        self.assertEqual(source, WRAPPER)
        self.assertRegex(pin, COMMIT)

    def test_workflow_and_policy_pins_match(self) -> None:
        """The engine rejects a policy commit that differs from its own."""
        pin = self.review["uses"].partition("@")[2]
        self.assertEqual(self.review["with"]["personas_ref"], pin)

    def test_review_receives_only_the_provider_key(self) -> None:
        """Inherited secrets expose every secret to an untrusted diff."""
        self.assertEqual(
            self.review["secrets"],
            {"MODEL_API_KEY": "${{ secrets.OLLAMA_API_KEY }}"},
        )

    def test_caller_grants_the_permissions_of_the_wrapper(self) -> None:
        """GitHub rejects a called workflow that requests more access."""
        self.assertEqual(self.review["permissions"], WRAPPER_PERMISSIONS)
        self.assertEqual(self.workflow["permissions"], {"contents": "read"})

    def test_caller_runs_default_branch_code(self) -> None:
        """A pull request cannot edit a workflow_run caller."""
        self.assertEqual(list(self.workflow[True]), ["workflow_run"])


if __name__ == "__main__":
    unittest.main()
