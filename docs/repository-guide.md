# Repository guide

Project facts for `abuzucom/1a2n-video-curator`. `AGENTS.md` holds the policy.

## Commands

- Install: none, zero runtime dependencies (`npm install` is a no-op).
- Dev/run: `node server.js` (or `npm start`) starts the local HTTP server;
  open a browser to the printed localhost URL.
- Test: `python scripts/run_tests.py` runs the adoption test suite. The app
  has no automated tests; changes are validated end to end by running the app.
- Lint: `make lint` (or `python scripts/lint_style.py`) checks style rules.
  `make check` (or `python scripts/sync.py --check`) checks tool-copy sync.
- Build: none, static files are served as-is, no bundler or transpile step.

## Do not touch

- `.video-curator-progress.json`: runtime-generated curation state, lives in
  the target video folder being curated, gitignored, never commit.
- `_rejected/`: runtime-generated folder created when rejecting videos,
  gitignored, never commit.
- No vendored or generated source exists in this repo; fully flat, hand-written
  files only.

## Architecture

- Zero-dependency Node.js (>=18) local web app for triaging a folder of videos
  via a browser UI (Keep/Reject/Undo).
- `server.js` (~31KB): plain Node `http` server, no framework. Routes:
  `GET /`, `GET /api/status`, `GET /api/next`, `GET /api/ping`,
  `POST /api/bye`, `POST /api/browse`, `POST /api/folder`, `POST /api/decide`,
  `POST /api/undo`, `POST /api/reset`, static asset serving, range-request
  video streaming. Covers native OS folder-picker dialog, DNS-rebinding
  protection (Host header check), and per-session API token.
- `app.js` (~6KB): vanilla client-side JS, drives the browser UI against the
  API above.
- `index.html` / `styles.css`: single-page UI shell and styling.
- Entry points: `node server.js` (all platforms), `start.cmd` (Windows).

## Gotchas

- Zero-dependency is a deliberate constraint; do not add npm dependencies
  without strong justification.
- DNS-rebinding guard rejects non-localhost Host headers; be careful testing
  under a different hostname or proxy.
- `start.cmd` is the Windows entry point and must stay behaviorally in sync
  with `node server.js`.
- `engines.node >= 18` in `package.json`; avoid APIs newer than Node 18.
- No CI or automated tests for the app itself.

## Read before touching

- `README.md`: usage, purpose, and current feature set.
- `package.json`: confirms zero-dependency philosophy and Node engine
  constraint.
