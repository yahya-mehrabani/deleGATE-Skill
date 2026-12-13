# Runtime configuration

`runtime: auto | headless | herdr`.

## auto (default)

Prefers headless when available. `auto` may fall back to another authorized
runtime; the fallback is recorded on the execution as `runtime_fallback_from`
and reported in status output — never silent.

## headless

Strict. Selection errors if python3 (required for the execution layer) is
missing; never falls back. See the headless runtime doc in the skill:
`.agents/skills/delegate/runtimes/headless/runtime.md`.

## herdr

Strict + double opt-in:

1. `runtimes.herdr.authorized: true` (trusted/user config recommended).
2. `HERDR_ENV=1` in the environment for **current-session** control
   (`check_current_session_control` refuses otherwise with an actionable
   message).
3. Start/cancel templates must come from user configuration built against the
   installed Herdr CLI (`herdr --help`); delegate never invents IDs, never
   runs bare `herdr`, never stops user-owned panes or the main server, and
   never falls back to headless when herdr was explicitly selected.

Without templates, cancel returns outcome `unknown` rather than guessing.

## Selection checks performed

Authorization (herdr opt-in), availability (`is_available`), task
compatibility (e.g. blocked-state detection limitations), and security
constraints. Failures are reported with the exact missing requirement.
