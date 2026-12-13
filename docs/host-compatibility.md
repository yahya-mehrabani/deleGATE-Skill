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
