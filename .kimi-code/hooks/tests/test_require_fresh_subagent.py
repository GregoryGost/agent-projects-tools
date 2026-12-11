"""Exercise the optional Kimi guard using documented stdin and exit codes."""
import json
from pathlib import Path
import subprocess
import sys
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "require_fresh_subagent.py"


class FreshAgentTests(unittest.TestCase):
    def invoke(self, tool="Agent", **args):
        payload = {"hook_event_name": "PreToolUse", "tool_name": tool,
                   "tool_input": {"subagent_type": "code-reviewer",
                                  "description": "Review scoped change",
                                  "prompt": "Review the assigned snapshot", **args}}
        return self.run_payload(json.dumps(payload))

    def run_payload(self, payload):
        return subprocess.run([sys.executable, str(SCRIPT)], input=payload,
                              text=True, capture_output=True, check=False)

    def test_fresh_agent(self):
        for extra in ({}, {"model": "verified-alias"}, {"run_in_background": False}):
            with self.subTest(extra=extra):
                self.assertEqual(self.invoke(**extra).returncode, 0)

    def test_resume_denied_even_if_empty(self):
        for value in ("agent-1", "", None):
            with self.subTest(value=value):
                self.assertEqual(self.invoke(resume=value).returncode, 2)

    def test_swarm_and_background_denied(self):
        self.assertEqual(self.invoke(tool="AgentSwarm").returncode, 2)
        self.assertEqual(self.invoke(resume_agent_ids=["a"]).returncode, 2)
        self.assertEqual(self.invoke(run_in_background=True).returncode, 2)

    def test_missing_role_and_prompt(self):
        for field in ("subagent_type", "description", "prompt"):
            with self.subTest(field=field):
                self.assertEqual(self.invoke(**{field: ""}).returncode, 2)

    def test_bad_event_or_input(self):
        for payload in ("not json", "[]", "{}", '{"hook_event_name":"Stop"}',
                        '{"hook_event_name":"PreToolUse","tool_name":"Agent","tool_input":[]}',
                        '{"hook_event_name":"PreToolUse","tool_name":"Bash","tool_input":{}}'):
            with self.subTest(payload=payload):
                self.assertEqual(self.run_payload(payload).returncode, 2)


if __name__ == "__main__":
    unittest.main()
