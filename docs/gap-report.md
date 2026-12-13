# Gap report — known limitations and unverified integrations

Honest accounting per the Definition of Done. Everything below is implemented
but **not verified against real external systems** in the implementation
environment (no provider agent CLIs, no Herdr, no PyYAML/pytest — stdlib only).

## Implemented but not integration-tested

1. **Real agent adapters (claude, codex, opencode, gemini)** — command shapes
   follow each tool's documented CLI behavior, but none was executed against an
   installed CLI. Model lists are therefore unverified, and several
   capabilities are deliberately `unknown`. First validation step: run
   `discover-agents` on a host with the CLIs installed, then execute one real
   task per agent and reconcile the parsed output.
2. **Herdr runtime** — opt-in enforcement, session-safety checks, and
   template-driven start/poll/cancel are unit-tested with mocked command
   output. Never run against a real Herdr installation; template syntax is
   intentionally not invented.
3. **Cross-process exit-code observation** — a headless child's true exit code
   is observable only by the process that spawned it. Cross-process polls
   classify from captured output and process identity. Recovery from a
   separate CLI invocation may therefore finalize from output rather than the
   exit code (documented in state-and-recovery.md).
4. **Host compatibility** — the matrix in host-compatibility.md is uniformly
   "To validate — unknown"; no target host ran this skill.

## Test-ledger distinctions

- The E2E demonstration (docs/e2e-demo.md) uses the **mock agent**; it is a
  real end-to-end exercise of the execution layer (real processes, real git
  worktrees, real state) but **not** a real provider integration.
- Adapter output parsing tests use captured-output fixtures.
- Herdr tests use mocked command output.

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
