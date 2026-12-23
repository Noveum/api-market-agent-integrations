import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
SKILLS = {
    "create-images",
    "create-video-and-audio",
    "get-started",
    "transcribe-and-read",
}
FILES = {"mcp.json", "plugin.json", "assets/logo.png"} | {
    f"skills/{skill}/SKILL.md" for skill in SKILLS
}


class OpenAIPackageTest(unittest.TestCase):
    def test_build_is_reproducible_and_contains_only_the_plugin(self):
        with tempfile.TemporaryDirectory() as folder:
            archives = [Path(folder, name) for name in ("one.zip", "two.zip")]
            for archive in archives:
                subprocess.run(
                    [sys.executable, str(ROOT / "build.py"), str(archive)],
                    check=True,
                    capture_output=True,
                )
            self.assertEqual(archives[0].read_bytes(), archives[1].read_bytes())
            with ZipFile(archives[0]) as archive:
                self.assertEqual(sorted(archive.namelist()), sorted(FILES))
                for name in FILES:
                    self.assertEqual(archive.read(name), (ROOT / name).read_bytes())

    def test_publisher_identity_and_review_scenarios(self):
        manifest = json.loads((ROOT / "plugin.json").read_text())
        self.assertEqual(
            (manifest["name"], manifest["version"]), ("api-market", "1.3.0")
        )
        self.assertEqual(
            manifest["repository"],
            "https://github.com/Noveum/api-market-agent-integrations",
        )
        extension = manifest["extensions"]["com.openai"]
        self.assertNotIn("apps", extension)
        ui = extension["interface"]
        self.assertEqual(ui["composerIcon"], ui["logo"])
        logo = (ROOT / ui["logo"]).read_bytes()
        self.assertEqual(
            hashlib.sha256(logo).hexdigest(),
            "f6aa3cf598e6fd9bfb3b2b9d4b3d777ba79e769d3f55433482fc6063e77bb006",
        )
        server = json.loads((ROOT / "mcp.json").read_text())["mcpServers"]
        self.assertEqual(
            server,
            {
                "api-market": {
                    "url": "https://api.market/api/mcp/openai",
                    "type": "streamable-http",
                }
            },
        )
        cases = extension["review"]["test_cases"]
        self.assertGreaterEqual(len(cases["positive"]), 5)
        self.assertGreaterEqual(len(cases["negative"]), 3)
        self.assertTrue(
            any(
                "list_marketplace_api_operations" in case["tools_triggered"]
                for case in cases["positive"]
            )
        )
        self.assertTrue(
            any(
                "check_marketplace_api_usage" in case["tools_triggered"]
                for case in cases["positive"]
            )
        )

    def test_reviewer_prompts_do_not_start_paid_jobs(self):
        manifest = json.loads((ROOT / "plugin.json").read_text())
        cases = manifest["extensions"]["com.openai"]["review"]["test_cases"]
        read_only = {
            "search_marketplace_apis",
            "list_marketplace_api_operations",
            "check_marketplace_api_usage",
            "compare_media_models",
            "media_get_job",
        }
        for case in cases["positive"]:
            tools = {name.strip() for name in case["tools_triggered"].split(",")}
            if tools - read_only:
                with self.subTest(prompt=case["prompt"]):
                    self.assertIn("dry_run=true", case["expected_behavior"])
                    self.assertIn("do not run", case["prompt"].lower())
        self.assertTrue(
            all(case["tools_triggered"] == "" for case in cases["negative"])
        )

    def test_media_skills_distinguish_quotes_from_authorized_execution(self):
        for name in (
            "create-images",
            "create-video-and-audio",
            "transcribe-and-read",
            "get-started",
        ):
            body = (ROOT / "skills" / name / "SKILL.md").read_text()
            with self.subTest(skill=name):
                self.assertIn("dry_run", body)
                self.assertIn("authorized", body.lower())
                self.assertIn("media_get_job", body)
                self.assertIn("cost_usd", body)

    def test_onboarding_covers_paging_tool_visibility_and_the_published_usage_flow(
        self,
    ):
        manifest = json.loads((ROOT / "plugin.json").read_text())
        skill = (
            ROOT / manifest["extensions"]["com.openai"]["onboardingSkill"]
        ).read_text()
        for field in (
            "search_marketplace_apis",
            "onlyWithNamedOperations",
            "list_marketplace_api_operations",
            "toolName",
            "inputSchema",
            "check_marketplace_api_usage",
            "namedOperationCount",
            "page",
        ):
            with self.subTest(field=field):
                self.assertIn(field, skill)
        for name in SKILLS:
            lines = (ROOT / "skills" / name / "SKILL.md").read_text().splitlines()
            self.assertEqual(lines[:2], ["---", f"name: {name}"])
            self.assertTrue(lines[2].startswith("description: "))


if __name__ == "__main__":
    unittest.main()
