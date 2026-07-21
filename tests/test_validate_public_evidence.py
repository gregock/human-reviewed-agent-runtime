from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]


def run_validator(cwd: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-m", "scripts.validate_public_evidence"],
        cwd=cwd,
        text=True,
        capture_output=True,
    )


class ValidatePublicEvidenceTests(unittest.TestCase):
    maxDiff = None

    def make_repo_copy(self) -> tuple[tempfile.TemporaryDirectory[str], Path]:
        temp_dir = tempfile.TemporaryDirectory()
        root = Path(temp_dir.name)
        listed_files = subprocess.run(
            ["git", "ls-files", "--cached", "--others", "--exclude-standard"],
            cwd=REPO_ROOT,
            check=True,
            text=True,
            capture_output=True,
        ).stdout.splitlines()

        for relative in listed_files:
            source = REPO_ROOT / relative
            target = root / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(source.read_text(encoding="utf-8"), encoding="utf-8")

        subprocess.run(["git", "init"], cwd=root, check=True, capture_output=True, text=True)
        subprocess.run(["git", "add", "."], cwd=root, check=True, capture_output=True, text=True)
        return temp_dir, root

    def test_repository_validates_successfully(self) -> None:
        result = run_validator(REPO_ROOT)
        self.assertEqual(result.returncode, 0, msg=result.stdout + result.stderr)
        self.assertIn("Public evidence validation passed", result.stdout)

    def test_missing_public_validation_heading_fails(self) -> None:
        temp_dir, root = self.make_repo_copy()
        self.addCleanup(temp_dir.cleanup)

        readme = root / "README.md"
        readme.write_text(
            readme.read_text(encoding="utf-8").replace("## Public Validation\n\n", "", 1),
            encoding="utf-8",
        )

        result = run_validator(root)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("README.md", result.stdout)
        self.assertIn("missing required Public Validation section heading", result.stdout)

    def test_missing_readme_validation_command_fails(self) -> None:
        temp_dir, root = self.make_repo_copy()
        self.addCleanup(temp_dir.cleanup)

        readme = root / "README.md"
        readme.write_text(
            readme.read_text(encoding="utf-8").replace("python -m scripts.check", "python -m scripts.missing", 1),
            encoding="utf-8",
        )

        result = run_validator(root)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("README.md", result.stdout)
        self.assertIn("missing canonical validation command", result.stdout)

    def test_validation_doc_command_without_readme_command_still_fails(self) -> None:
        temp_dir, root = self.make_repo_copy()
        self.addCleanup(temp_dir.cleanup)

        readme = root / "README.md"
        readme.write_text(
            readme.read_text(encoding="utf-8").replace("python -m scripts.check", "python -m scripts.missing", 1),
            encoding="utf-8",
        )

        validation_doc = root / "docs/validation.md"
        self.assertIn("python -m scripts.check", validation_doc.read_text(encoding="utf-8"))

        result = run_validator(root)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("README.md", result.stdout)
        self.assertIn("missing canonical validation command", result.stdout)

    def test_missing_private_runtime_boundary_statement_fails(self) -> None:
        temp_dir, root = self.make_repo_copy()
        self.addCleanup(temp_dir.cleanup)

        readme = root / "README.md"
        readme.write_text(
            readme.read_text(encoding="utf-8").replace("It does not validate the private runtime itself.\n", "", 1),
            encoding="utf-8",
        )

        result = run_validator(root)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("README.md", result.stdout)
        self.assertIn("missing explicit public validation boundary statement", result.stdout)

    def test_missing_manifest_reference_fails(self) -> None:
        temp_dir, root = self.make_repo_copy()
        self.addCleanup(temp_dir.cleanup)

        manifest = root / "public-proof/manifest/evidence-manifest.md"
        manifest.write_text(
            manifest.read_text(encoding="utf-8")
            + "\n| `public-proof/scenarios/missing.md` | Synthetic public illustration | x | x | x | x | x | x |\n",
            encoding="utf-8",
        )

        result = run_validator(root)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("missing manifest reference", result.stdout)

    def test_unmarked_synthetic_scenario_fails(self) -> None:
        temp_dir, root = self.make_repo_copy()
        self.addCleanup(temp_dir.cleanup)

        scenario = root / "public-proof/scenarios/evidence-gating.md"
        scenario.write_text(
            scenario.read_text(encoding="utf-8").replace(
                "Type: synthetic public illustration",
                "Type: scenario",
            ),
            encoding="utf-8",
        )

        result = run_validator(root)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("scenario is not explicitly marked synthetic", result.stdout)

    def test_broken_markdown_link_fails(self) -> None:
        temp_dir, root = self.make_repo_copy()
        self.addCleanup(temp_dir.cleanup)

        readme = root / "README.md"
        readme.write_text(
            readme.read_text(encoding="utf-8") + "\n[Broken](docs/missing.md)\n",
            encoding="utf-8",
        )

        result = run_validator(root)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("broken Markdown link", result.stdout)

    def test_absolute_local_markdown_link_fails(self) -> None:
        temp_dir, root = self.make_repo_copy()
        self.addCleanup(temp_dir.cleanup)

        readme = root / "README.md"
        target = root / "docs/architecture.md"
        readme.write_text(
            readme.read_text(encoding="utf-8") + f"\n[Local absolute]({target})\n",
            encoding="utf-8",
        )

        result = run_validator(root)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("non-portable local Markdown link", result.stdout)

    def test_prohibited_runtime_artifact_fails(self) -> None:
        temp_dir, root = self.make_repo_copy()
        self.addCleanup(temp_dir.cleanup)

        artifact = root / "runtime-history.jsonl"
        artifact.write_text('{"event":"secret"}\n', encoding="utf-8")
        subprocess.run(["git", "add", "-f", "runtime-history.jsonl"], cwd=root, check=True, capture_output=True, text=True)

        result = run_validator(root)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("prohibited tracked runtime artifact", result.stdout)

    def test_invalid_claim_status_category_fails(self) -> None:
        temp_dir, root = self.make_repo_copy()
        self.addCleanup(temp_dir.cleanup)

        matrix = root / "docs/claim-evidence.md"
        matrix.write_text(
            matrix.read_text(encoding="utf-8").replace(
                "Retry and idempotency | active design work",
                "Retry and idempotency | publicly proven",
                1,
            ),
            encoding="utf-8",
        )

        result = run_validator(root)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("invalid claim status category", result.stdout)


if __name__ == "__main__":
    unittest.main()
