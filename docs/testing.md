# Testing

Run the full suite from the repository root:

```bash
python3 -m unittest discover -s tests -t .
```

114 tests, stdlib `unittest` only (no external dependencies).

## Coverage by area

| Area | File | Notes |
|---|---|---|
| Configuration & YAML subset | `tests/test_config.py` | layering, security floor, model/effort validation |
| State & persistence | `tests/test_state.py` | atomic writes, concurrency (threads), transitions, duplicate prevention, events |
| Security | `tests/test_security.py` | env allowlist, redaction, path containment, trust labels |
| Adapters | `tests/test_adapters.py` | registry, command construction, parsing, classification, antigravity refusal, instances |
| Runtimes | `tests/test_runtimes.py` | selection (incl. strict modes), herdr opt-in/session safety, headless lifecycle with real mock processes |
| Orchestration | `tests/test_orchestration.py` | dependencies, parallel, per-agent limits, redundant, approvals, nested, recovery |
| Worktree | `tests/test_worktree.py` | lifecycle, user-change protection, patch/merge, conflicts, cleanup safety |
| Results, roles, prompts | `tests/test_results_roles.py` | result contract, verification recording, prompt order, overrides |

## Real vs mocked — explicit ledger

- **Real**: all state, config, security, worktree, orchestration, and recovery
  tests run against real files, real git repositories, and real OS processes
  (the `mock` agent is a deterministic local Python process, not a stubbed
  function).
- **Mocked (fixtures only)**: adapter output parsing uses captured-output
  fixtures; Herdr tests use mocked command output; no real provider CLIs were
  available.
- **Implemented but not integration-tested**: claude/codex/opencode/gemini
  command construction against installed CLIs; Herdr against a real Herdr
  instance; cross-process exit-code observation.
- **E2E demonstration**: `tests` plus the documented E2E scenario in
  docs/testing run a complete request→result→integration cycle using the mock
  agent. This is a **mock E2E**, clearly labeled — it proves the execution
  layer end to end, not any provider integration.
