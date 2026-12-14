# Host compatibility

Host compatibility must be assessed against real hosts. Where a host was not
available in the implementation environment, entries are recorded as
**To validate — unknown**, never assumed.

| Capability | Claude Code | OpenAI Codex CLI | Google Antigravity | Other hosts |
|---|---|---|---|---|
| Skill discovery | To validate — unknown | To validate — unknown | To validate — unknown | To validate — unknown |
| Skill invocation (`/delegate`) | To validate — unknown | To validate — unknown | To validate — unknown | To validate — unknown |
| Reference file loading | To validate — unknown | To validate — unknown | To validate — unknown | To validate — unknown |
| Relative-path script calls | To validate — unknown | To validate — unknown | To validate — unknown | To validate — unknown |
| Script exec permissions | To validate — unknown | To validate — unknown | To validate — unknown | To validate — unknown |
| Shell execution of execution layer | To validate — unknown | To validate — unknown | To validate — unknown | To validate — unknown |
| Environment variable pass-through | To validate — unknown | To validate — unknown | To validate — unknown | To validate — unknown |
| Background processes / long runs | To validate — unknown | To validate — unknown | To validate — unknown | To validate — unknown |
| Output collection | To validate — unknown | To validate — unknown | To validate — unknown | To validate — unknown |
| Context limits for SKILL.md progressive disclosure | To validate — unknown | To validate — unknown | To validate — unknown | To validate — unknown |
| Runtime integration (headless/herdr) | To validate — unknown | To validate — unknown | To validate — unknown | To validate — unknown |
| Security behavior (sandbox flags, permissions) | To validate — unknown | To validate — unknown | To validate — unknown | To validate — unknown |

The matrix rows stay unvalidated on purpose: the implementation environment
does not run any of the target hosts, and installing an agent CLI is not the
same as the delegate skill being discoverable, invocable, and permission-safe
inside that host's skill system. Each row must be filled in only after the
skill actually runs inside that host.

## What was validated in the implementation environment

These are **agent CLI** integrations, not host integrations — they exercise
the execution layer's adapters and runtimes from a plain shell, not any host's
skill-loading behavior:

- `opencode` 1.19.6 (official installer): discovery, version detection, real
  model enumeration, command construction, JSONL event parsing, in-band error
  classification, and a real end-to-end execution
  (`tests/test_real_clis.py::TestRealOpenCode` — real spawn, real provider,
  persisted result; these tests skip honestly when the CLI is absent).
- `herdr` 0.9.5 (official installer): `herdr --help` verified as the only
  exploratory command. Herdr **session control** (driving panes via
  user-configured templates) remains unvalidated — it requires an interactive
  Herdr server and explicit opt-in that this environment cannot honestly
  provide.
- `claude`, `codex`, `gemini` CLIs: not installed, and no provider API keys
  were available; their adapters remain fixture-tested only.

## Design provisions for portability

- The execution layer is plain Python 3 stdlib invoked via an executable
  script; it needs only a POSIX shell and python3.
- All paths are resolved from explicit `--repo-root` or the current working
  directory; no host-specific assumptions.
- Agent adapters are separate from host assumptions: a host that cannot spawn
  `claude`/`codex` simply discovers them as not installed.
- SKILL.md uses progressive disclosure (core/, runtimes/, agents/, workflows/,
  docs references) so hosts with limited context load only what they need.
- Unknown compatibility is never filled in by assumption; validate each row on
  a real host and update this table.
