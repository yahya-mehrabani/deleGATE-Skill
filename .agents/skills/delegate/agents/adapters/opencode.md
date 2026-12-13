# OpenCode adapter (`opencode`)

Command: `opencode run [-m M] <prompt-file>`

- Non-interactive `run` subcommand; prompt via file argument.
- Model selection supported via `-m`; effort selection has no verified mapping
  (requested efforts are rejected).
- Output parsing is text-based; status derives from exit code plus heuristics.

Status: implemented against documented CLI behavior; **not verified against an
installed OpenCode CLI** in the implementation environment.
