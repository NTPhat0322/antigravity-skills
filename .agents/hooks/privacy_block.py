#!/usr/bin/env python3
"""
PreToolUse Read|Write|Edit|Bash hook — block access to sensitive files.

Detection logic lives in hooks/lib/privacy_checker.py.
Allow-list: add filenames/paths to privacyBlock.allowList in .ck.json to bypass.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "lib"))
from ck_config_utils import is_enabled
from hook_logger import HookLogger
from privacy_checker import check_bash, check_file, load_allow_list


def main() -> None:
    try:
        data = json.load(sys.stdin)
    except Exception:
        sys.exit(0)

    if not is_enabled("privacyBlock"):
        sys.stdout.write(json.dumps({"decision": "allow"}))
        sys.exit(0)

    log = HookLogger("privacy-block")
    allow_list = load_allow_list()
    tool_call = data.get("toolCall") or {}
    tool_name = tool_call.get("name") or data.get("tool_name", "")
    tool_call = data.get("toolCall") or {}
    tool_input = tool_call.get("args") or data.get("tool_input", {})

    if tool_name in ("Read", "Write", "Edit"):
        file_path = tool_input.get("file_path") or tool_input.get("TargetFile") or ""
        match = check_file(file_path, allow_list)
        if match:
            sys.stdout.write(json.dumps({
                "decision": "deny",
                "message": f"[privacy-block] Blocked: {Path(file_path).name!r} matches pattern '{match}'. To allow, add to privacyBlock.allowList in .ck.json or ask for explicit permission."
            }))
            sys.exit(0)

    elif tool_name == "Bash":
        cmd = tool_input.get("command", "")
        match = check_bash(cmd, allow_list)
        if match:
            sys.stdout.write(json.dumps({
                "decision": "deny",
                "message": f"[privacy-block] Blocked: Bash command references sensitive file ({match!r}). To allow, add to privacyBlock.allowList in .ck.json or ask for explicit permission."
            }))
            sys.exit(0)


if __name__ == "__main__":
    try:
        main()
    except Exception:
        sys.exit(0)
