# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.4.0] (2027-01-01)

### Added

- Added a Roadmap section to the README. It links the task index in the
  GitHub issues.

### Changed

- Adopt `abuzucom/agents` v2.92.0. The set covers the policy, its copies,
  the hooks, the checkers, the skills, the policy tests, and five workflows.
  `docs/template-drift.md` lists the local differences.
- Review pull requests with `abuzucom/agents-personas` v1.19.1. The foucault,
  euler, and freeman reviews run on every pull request. The adorno, generay,
  and havel reviews run on a label.
- Track `.claude/skills/` in Git.
- Move the pins in `upstream-files.json` to the adopted revisions.
- Corrected the README folder prompt steps. The page accepts a pasted path.
  Version 1.3.6 removed the Browse button.
- Corrected the `package.json` description. Keep moves a video to the `_keep`
  subfolder.

### Removed
- Remove the adopter record `adopters/1a2n-video-curator.md`.

## [1.3.6] (2026-09-18)

Merged versions: 1.3.5, 1.3.4, 1.3.3, 1.3.2, 1.3.1, 1.3.0, 1.2.0.

### Changed

- Removed folder Browse button and client event listeners.
- Removed duplicate closing brace in `server.js`.
- Cached compiled regular expression patterns at module level across `server.js`.
- Replaced string concatenation with Buffer chunk accumulation in `readRequestBody`.
- Extracted constant path and filename computations outside loops in `validateFolderPath`
  and `POST /api/decide`.
- Replaced prototype property lookups with Set lookups for unreviewed files in `scanFolder`.
- Cached static assets in memory to eliminate repeated disk I/O.
- Maintained an in-memory reviewed count in `state` to eliminate repeated JSON disk I/O
  on `/api/status` and `/api/next`.
- Replaced short variable names (`st`, `fd`, `fbErr`, `closeErr`, `btn`, `res`,
  `startBtn`, `err`) with descriptive names across `server.js` and `app.js`.
- Retained backward-compatible button aliases in `app.js`.
- Added descriptive verb-noun naming and backward-compatible aliases for
  functions across `server.js` and `app.js`.
- Added JSDoc docstrings with purpose explanations and parameter/return type
  hints for all functions in `server.js` and `app.js`.
- Simplified conditional logic across `server.js` and `app.js` to return boolean
  expressions directly instead of using verbose branches.
- Streamlined `rateLimit` cache updates and removed redundant property checks.
- Simplified `POST /api/browse` folder payload responses with a concise ternary.
- Replaced non-conforming emojis with text labels.
- Replaced non-conforming prose punctuation with conforming phrasing.
- `AGENTS.md` rewritten from 10-rule to 21-rule upstream template with
  repository-specific orientation (Commands, Do not touch, Architecture,
  Gotchas, Read before touching).
- Set `package.json` version to 1.2.0.
- Set the `package.json` `author` field to the GitHub noreply address, so the
  package metadata carries no private address and links to the GitHub account.
- Resynced `AGENTS.md` and its tool-specific copies with the current
  `abuzucom/agents` template: added the secrets, dependency-authorization,
  verify-state, and CI `persist-credentials` critical rules, adopted the
  new prose style (no em dashes, `Bad:`/`Good:` markers), and added
  `.copilot-instructions`, `.github/copilot-instructions.md`,
  `scripts/lint_style.py`, `Makefile`, `.pre-commit-config.yaml`,
  `.gitattributes`, and `.editorconfig`. Tooling and documentation only; no
  change to the app itself.

### Fixed

- Resolved issue where clicking the Browse button did not display the
  Windows File Explorer folder picker dialog. Removed hidden process window
  suppression from the PowerShell invocation in `server.js`.
- Configured the Windows folder picker to use the modern File Explorer
  Common Item Dialog (`IFileOpenDialog`) with visual styles enabled.
- Added visual feedback to the Browse button while the native folder picker
  dialog is open.
- Focused the Start button upon selecting a folder path from the picker.
- Enforced path-confinement precondition checks before invoking filesystem
  mutations and file reads in `loadProgress`, `saveProgress`, and
  `verifyCurationDirectory`.
- Removed redundant conditions checking already-guaranteed action values in
  `POST /api/decide` and `POST /api/undo`.
- Corrected range normalization order and eliminated redundant checks in
  `streamVideo`.
- Added defensive URL parsing for requests with missing or invalid Host headers.
- Restricted folder-confinement errors to folder-dependent routes.
- Eliminated contradictory completed-review message when triaging empty folders
  in `app.js`.
- Added explicit error handling and diagnostic logging to catch blocks across
  `server.js` and `app.js` to prevent silent failures.

### Added

- Adopted the `abuzucom/viim` brand and visual identity conventions.
- Added self-hosted `Libre Franklin` and `Cousine` WOFF2 fonts served
  directly by `server.js` for offline, zero-dependency typography.
- Implemented `abuzucom/viim` Dark, Grey, and Light theme variants with a
  header theme switcher persisting preference to `localStorage`.
- Styled triage buttons with strict monochromatic visual hierarchy.
- Added immutable cache-control and content-length headers for static font routes.
- Integrated `abuzucom/agents` policy source at commit
  `e2bec42415f0d918bb807186198290c13f051b4b`. Adopted `AGENTS.md` 21-rule
  framework with verified project orientation. Added all portable checker
  scripts, agent lifecycle hooks, test suite, and hook-coverage tooling.
  Added multi-client hook configurations for Claude, Codex, Gemini, and
  Antigravity. Added supporting policy documentation under
  `docs/agent-policy/`. Updated `Makefile` with `test`, `identity`, and
  `changelog` targets. Updated `.pre-commit-config.yaml` with local hooks.
  Adopted CI workflows `sync-check.yml`, `agents-compliance.yml`, and
  `agents-md-compliance.yml`.
- Integrated `abuzucom/foucault` PR security review pipeline at commit
  `551a8000a33ba1955d5e9ed79c9f08daacc4ae99`. Added `AUDIT.md` pinned in
  root, `security-review-pr.yml`, `security-review.yml`, and
  `immutable-conflict-check.yml` workflows, `ci/` support scripts, and
  `check_compliance_tree.py` / `check_pr_review_response.py` checkers.
- Created `DRIFT.md` documenting deviations from the upstream template.
- Created `adopters/1a2n-video-curator.md` adoption record.
- Created `upstream-files.json` tracking both upstream repository pins.
- Created `shared-files.json` for gate integrity manifest.

## [1.1.0] (2026-07-24)

### Added

- Native OS folder-picker ("Browse...") for choosing the video folder, with
  a per-session API token and DNS-rebinding protection on the local server.
- Path validation, a `_keep` folder, banned-port enforcement, and a
  zombie-instance fallback when a prior server instance is still running.

### Fixed

- Multiple security hardening fixes: keep-alive race, an overly strict
  `realpath` check, and folder-picker failures on Windows and Linux
  (silent failures, a dialog stuck behind the browser window, and a
  server crash on Windows/Edge).

## [1.0.0] (2026-07-11)

### Added

- Initial local, zero-dependency video triage app: shuffled Keep/Reject/
  Undo review of a folder of videos through a browser UI, auto-mute with
  an unmute toggle, and auto-keep when a video plays to the end.
- Adopted `abuzucom/agents` AI-instruction conventions (`AGENTS.md` and
  synced tool-specific copies).
