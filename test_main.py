import subprocess
import tempfile
import textwrap
import unittest
from datetime import date
from pathlib import Path


class MainProgramTests(unittest.TestCase):
    def setUp(self):
        self.project_root = Path(__file__).resolve().parent
        self.main_py = self.project_root / "main.py"

    def run_main(self, cwd: Path, arg: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            ["python", str(self.main_py), arg],
            cwd=cwd,
            capture_output=True,
            text=True,
        )

    def test_runs_and_updates_date_when_older(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            tmp = Path(tmpdir)
            conf = tmp / "example.conf"
            conf.write_text(
                textwrap.dedent(
                    """\
                    [DEFAULT]
                    command = echo test-run
                    date = 2000-01-01
                    """
                ),
                encoding="utf-8",
            )

            result = self.run_main(tmp, "example")

            self.assertEqual(result.returncode, 0, msg=result.stderr)
            self.assertIn("command: echo test-run", result.stdout)
            self.assertIn("test-run", result.stdout)
            self.assertIn("updated date:", result.stdout)

            updated = conf.read_text(encoding="utf-8")
            self.assertNotIn("date = 2000-01-01", updated)

    def test_skips_when_date_is_today(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            tmp = Path(tmpdir)
            today = date.today().isoformat()

            conf = tmp / "example.conf"
            conf.write_text(
                textwrap.dedent(
                    f"""\
                    [DEFAULT]
                    command = echo should-not-run
                    date = {today}
                    """
                ),
                encoding="utf-8",
            )

            result = self.run_main(tmp, "example")

            self.assertEqual(result.returncode, 0, msg=result.stderr)
            self.assertIn("Skipping command", result.stdout)
            self.assertNotIn("\nshould-not-run\n", f"\n{result.stdout}\n")


if __name__ == "__main__":
    unittest.main()



