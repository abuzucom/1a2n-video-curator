# 1a2n-video-curator adoption record

## abuzucom/agents adoption

- **Pinned commit:** `e2bec42415f0d918bb807186198290c13f051b4b`
- **AGENTS.md:** Complete 21-rule policy verbatim.
  Repository-specific orientation block replaces upstream source-repo block.
- **Checkers:** Complete set of portable checkers under `scripts/`.
- **Hooks:** Complete gate set under `hooks/` with multi-client configurations
  under `.agents/`, `.claude/`, `.codex/`, and `.gemini/`.
- **Supporting documents:** Adopted under `docs/agent-policy/`.
- **CI:** `sync-check.yml`, `agents-compliance.yml`, and `agents-md-compliance.yml`.
- **Tests:** Complete test suite under `tests/` with `scripts/run_tests.py`
  runner and hook-coverage tooling.

## abuzucom/agents-personas adoption

- **Pinned commit:** `4b2624956d78c5bdbc9c3c9671e514bb90273bb6`, version 1.20.8.
- **Workflow:** `security-review-pr.yml` calls the foucault security review.
- **Requirements:** The review needs the `OLLAMA_API_KEY` GitHub Actions secret.

## abuzucom/foucault adoption

- **Pinned commit:** `551a8000a33ba1955d5e9ed79c9f08daacc4ae99`
- **Status:** GitHub no longer finds the source repository.
  `abuzucom/agents-personas` holds the archive and the successor.
- **Kept files:** `AUDIT.md`, `security-review.yml`, the `ci/` adapter, and
  `scripts/check_pr_review_response.py` remain. No workflow calls them.
- **Active files:** `immutable-conflict-check.yml` and
  `scripts/check_compliance_tree.py` still scan each pull request.
