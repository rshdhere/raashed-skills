import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
from unittest.mock import patch


SKILLS = Path(__file__).resolve().parents[1] / "skills"
CONTRIBUTION = SKILLS / "oss-contribution" / "scripts"
EXCLUDE = SKILLS / "project-agent-setup" / "scripts" / "exclude_new_files.py"


def command(repo, *args, check=True):
    env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")
    return subprocess.run(args, cwd=repo, env=env, capture_output=True, text=True, check=check)


class HelperTests(unittest.TestCase):
    def test_scout_reports_partial_api_search(self):
        spec = spec_from_file_location("issue_scout", CONTRIBUTION / "issue_scout.py")
        scout = module_from_spec(spec)
        spec.loader.exec_module(scout)
        response = {"total_count": 0, "items": [], "incomplete_results": True}
        argv = ["issue_scout.py", "--repo", "example/project", "find", "--query", "cache"]
        output = io.StringIO()
        with patch.object(scout, "gh_json", return_value=response), patch.object(sys, "argv", argv):
            with redirect_stdout(output):
                status = scout.main()
        result = json.loads(output.getvalue())
        self.assertEqual(status, 1)
        self.assertEqual(result["coverage"], "partial")
        self.assertTrue(result["gaps"])

    def test_pr_draft_uses_target_template_for_partial_issue(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = Path(directory)
            command(repo, "git", "init", "-q", "-b", "target")
            command(repo, "git", "config", "user.name", "Test Fixture")
            command(repo, "git", "config", "user.email", "fixture@example.invalid")
            template = repo / ".github" / "pull_request_template.md"
            template.parent.mkdir()
            template.write_text("Original template\n")
            command(repo, "git", "add", ".github")
            command(repo, "git", "commit", "-qm", "Original template")
            command(repo, "git", "switch", "-qc", "topic")
            (repo / "change.txt").write_text("Patch\n")
            command(repo, "git", "add", "change.txt")
            command(repo, "git", "commit", "-qm", "Topic change")
            command(repo, "git", "switch", "-q", "target")
            template.write_text("Updated target checklist\n")
            command(repo, "git", "commit", "-qam", "Update target template")
            command(repo, "git", "switch", "-q", "topic")
            draft = command(repo, sys.executable, CONTRIBUTION / "pr_brief.py", "--base", "target",
                            "--body", "--issue", "42", "--partial")
            self.assertEqual(draft.stdout, "Refs #42\n\nUpdated target checklist\n")

    def test_setup_excludes_only_new_private_files(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = Path(directory)
            command(repo, "git", "init", "-q")
            (repo / "AGENTS.md").write_text("Shared instructions\n")
            command(repo, "git", "add", "AGENTS.md")
            new = ".agents/context/project.md"
            refused = command(repo, sys.executable, EXCLUDE, new, "AGENTS.md", check=False)
            self.assertNotEqual(refused.returncode, 0)
            self.assertEqual(command(repo, "git", "check-ignore", new, check=False).returncode, 1)
            command(repo, sys.executable, EXCLUDE, new)
            self.assertEqual(command(repo, "git", "check-ignore", new).stdout.strip(), new)
            self.assertEqual(command(repo, "git", "ls-files").stdout, "AGENTS.md\n")
            self.assertEqual(command(repo, "git", "check-ignore", "--no-index", "AGENTS.md",
                                     ".agents/context/other.md", check=False).returncode, 1)


if __name__ == "__main__":
    unittest.main()
