# Gap report — known limitations and unverified integrations

Honest accounting per the Definition of Done. The implementation environment
has no PyYAML/pytest (stdlib only) and no provider API keys; `opencode` 1.19.6
and `herdr` 0.9.5 were installed from their official installers and used for
real-CLI validation (see docs/testing.md for the ledger).

## Validated against real CLIs

1. **OpenCode adapter (v1.1)** — validated against the real `opencode` CLI
   1.19.6: executable/version discovery, real model enumeration
   (`opencode models`), command construction, JSONL event-stream parsing,
   in-band error handling, and a **real end-to-end execution** (discover →
   plan → spawn → parse → persisted result) using a free provider model
   (`tests/test_real_clis.py`). Reasoning effort stays unsupported: `--variant`
   exists but is provider-specific and failed server-side in testing.
2. **Herdr CLI presence** — `herdr` 0.9.5 installed from the official
   installer (https://herdr.dev/install.sh); `herdr --help` verified as the
   exploratory command.

## Implemented but not integration-tested

1. **Agent adapters: claude, codex, gemini, antigravity** — command shapes
   follow each tool's documented CLI behavior; none was executed against an
   installed CLI (CLIs absent and no provider credentials available in this
   environment). Model lists for these adapters are unverified and several
   capabilities are deliberately `unknown`.
2. **Provider credentials** — no `ANTHROPIC_API_KEY` / `OPENAI_API_KEY` /
   Gemini key was available, so authenticated-model execution for claude, and
   codex stays unvalidated. OpenCode was exercised via its free provider
   models, which require no key.
3. **Herdr session control** — opt-in enforcement, session-safety checks, and
   template-driven start/poll/cancel are unit-tested with mocked command
   output, and the real CLI's `--help` was verified, but the runtime has
   **not** driven a real Herdr session (that requires an interactive Herdr
   server plus user-configured `start_command`/`pane_id` templates, which
   delegate correctly refuses to invent).
4. **Cross-process exit-code observation** — a headless child's true exit code
   is observable only by the process that spawned it. Cross-process polls
   classify from captured output and process identity. Recovery from a
   separate CLI invocation may therefore finalize from output rather than the
   exit code (documented in state-and-recovery.md).
5. **Host compatibility** — the matrix in host-compatibility.md remains
   "To validate — unknown"; no target host (Claude Code, Codex CLI,
   Antigravity) ran this skill in the implementation environment.

## Test-ledger distinctions

- **Real provider integration**: `tests/test_real_clis.py::TestRealOpenCode`
  runs against the installed `opencode` CLI 1.19.6 and its live provider,
  including one real end-to-end execution. Skips honestly when the CLI is
  absent.
- The E2E demonstration (docs/e2e-demo.md) uses the **mock agent**; it is a
  real end-to-end exercise of the execution layer (real processes, real git
  worktrees, real state) but **not** a real provider integration.
- Adapter output parsing for claude/codex/gemini/antigravity uses
  captured-output fixtures.
- Herdr runtime tests use mocked command output (plus one real
  `herdr --help` check).

## Scope notes

- The YAML parser is a subset (maps, block sequences, inline lists, quoted
  strings, literal blocks). Anchors/aliases are rejected rather than
  interpreted; use `.agents/delegate.json` for anything the subset cannot
  express.
- Cost budgets (`limits.cost_budget`) are config + reporting hooks; there is
  no billing integration, so any cost figure is an estimate.
- Blocked-state detection in the headless runtime is `unsupported` (reported
  honestly in capabilities).
- `auto` runtime falls back only between authorized runtimes and records the
  fallback; strict modes never fall back (enforced and tested).
- Some free OpenCode models return server-side `UnknownError`; the adapter
  reports this as a limitation rather than guaranteeing model availability.
