from __future__ import annotations

import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "ethorx-agentops"


class EthorXAgentOpsPluginTests(unittest.TestCase):
    def test_uses_one_native_http_server(self) -> None:
        config = json.loads((PLUGIN / ".mcp.json").read_text(encoding="utf-8"))
        self.assertEqual(
            config,
            {
                "mcpServers": {
                    "ethorx-agentops": {
                        "type": "http",
                        "url": "https://mcp.ethorx.com/mcp",
                    }
                }
            },
        )

    def test_manifests_share_a_release_version(self) -> None:
        codex = json.loads(
            (PLUGIN / ".codex-plugin" / "plugin.json").read_text(encoding="utf-8")
        )
        claude = json.loads(
            (PLUGIN / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8")
        )
        self.assertEqual(codex["version"], claude["version"])
        self.assertRegex(codex["version"], re.compile(r"^\d+\.\d+\.\d+$"))
        self.assertIn("Write", codex["interface"]["capabilities"])

    def test_core_skill_does_not_advertise_extended_tools(self) -> None:
        skill = (PLUGIN / "skills" / "project-workspace" / "SKILL.md").read_text(
            encoding="utf-8"
        )
        for tool_name in (
            "get_project_plan",
            "save_project_milestone",
            "save_project_task",
            "add_project_task_comment",
            "list_project_evidence",
            "register_project_evidence",
            "list_project_reports",
            "save_project_report",
        ):
            self.assertNotIn(tool_name, skill)


if __name__ == "__main__":
    unittest.main()
