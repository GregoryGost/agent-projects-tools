"""Optional Kimi Code PreToolUse guard; install only in a trusted user config."""
import json
import sys


def main():
    """Block unsupported dispatches; Kimi interprets exit 2 as deliberate denial."""
    try:
        event = json.load(sys.stdin)
        if not isinstance(event, dict) or event.get("hook_event_name") != "PreToolUse":
            raise ValueError("Unexpected event: cannot verify fresh dispatch.")
        tool = event.get("tool_name")
        if tool == "AgentSwarm":
            raise ValueError("AgentSwarm is not supported by this project adapter.")
        if tool != "Agent":
            raise ValueError("Unexpected tool: cannot verify fresh dispatch.")
        args = event.get("tool_input")
        if not isinstance(args, dict):
            raise ValueError("Invalid Agent arguments.")
        if "resume" in args:
            raise ValueError("New assignments must omit resume and start fresh.")
        if "resume_agent_ids" in args:
            raise ValueError("Resuming agents is forbidden.")
        for field in ("subagent_type", "description", "prompt"):
            if not isinstance(args.get(field), str) or not args[field].strip():
                raise ValueError(f"Fresh Agent requires explicit {field}.")
        if args.get("run_in_background", False) is not False:
            raise ValueError("This adapter supports foreground Agent calls only.")
    except (ValueError, TypeError, UnicodeError) as error:
        print(str(error), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
