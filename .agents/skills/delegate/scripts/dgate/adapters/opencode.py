"""OpenCode adapter.

Targets the documented OpenCode non-interactive interface:
  opencode run [-m provider/model] "<prompt>"

Model identifiers are provider-qualified (e.g. anthropic/claude-...), so the
requested model is passed through unchanged. Reasoning-effort flags are not
documented for `opencode run`; canonical efforts are unsupported here.
"""

from .base import BaseAdapter, register


class OpenCodeAdapter(BaseAdapter):
    id = "opencode"
    display_name = "OpenCode"
    adapter_version = "1.0"
    executable_names = ["opencode"]
    documented_cli = "opencode run (non-interactive run mode)"

    def capabilities(self):
        return {
            "headless": True,
            "structured_output": False,
            "model_selection": True,
            "effort_selection": False,
            "cancellation": "unknown",
            "authentication_check": "unknown",
            "permission_flags": "unknown",
            "session_continuation": True,
            "stdin_prompt": False,
        }

    def effort_mapping(self):
        return {}

    def known_models(self):
        return []

    def limitations(self):
        return [
            "Output is plain text; results are composed from captured output.",
            "No documented reasoning-effort flag.",
        ]

    def build_command(self, execution, prompt_file, config):
        argv = ["opencode", "run"]
        if execution.get("requested_model"):
            argv += ["-m", execution["requested_model"]]
        return argv

    def parse_output(self, stdout, stderr, exit_code, execution):
        result = {
            "status": "unknown", "summary": None, "findings": [],
            "errors": [], "effective_model": execution.get("requested_model"),
            "effective_effort": None,
        }
        if stdout.strip():
            result["summary"] = stdout.strip()[-4000:]
            result["status"] = "completed"
        if exit_code != 0:
            result["status"] = "failed"
            result["errors"].append(stderr.strip() or "opencode exited with code %s" % exit_code)
        return result


register(OpenCodeAdapter)
