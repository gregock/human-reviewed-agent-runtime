"""Validate the public-safe architecture and evidence package."""

from __future__ import annotations

import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = (
    Path("README.md"),
    Path("docs/architecture.md"),
    Path("docs/orchestration.md"),
    Path("docs/safety-boundaries.md"),
    Path("docs/validation.md"),
    Path("docs/claim-evidence.md"),
    Path("public-proof/README.md"),
    Path("public-proof/manifest/evidence-manifest.md"),
    Path("public-proof/scenarios/evidence-gating.md"),
    Path("public-proof/scenarios/human-review-boundary.md"),
)

RECOGNIZED_STATUSES = {
    "implemented in the private runtime",
    "documented architecture",
    "synthetic public illustration",
    "active design work",
    "not independently validated by this repository",
    "not published",
}

REQUIRED_README_STATEMENT = (
    "`A public-safe architecture and system-design case study, not a runnable "
    "copy of the private runtime.`"
)
REQUIRED_BOUNDARY_STATEMENT = "It does not validate the private runtime itself."
REQUIRED_VALIDATION_COMMAND = "python -m scripts.check"
REQUIRED_PUBLIC_VALIDATION_HEADING = "## Public Validation"

PROHIBITED_PATTERNS = (
    ".env",
    ".env.local",
    ".env.production",
    ".env.development",
    ".db",
    ".sqlite",
    ".sqlite3",
    ".log",
    ".jsonl",
    ".dump",
    ".bak",
    ".backup",
    ".export",
    "cookies",
    "session",
    "recording",
)

MARKDOWN_LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
MERMAID_OPEN_RE = re.compile(r"^```mermaid\s*$", re.MULTILINE)
MERMAID_CLOSE_RE = re.compile(r"^```\s*$", re.MULTILINE)
INLINE_CODE_RE = re.compile(r"`([^`]+)`")
WINDOWS_ABSOLUTE_LINK_RE = re.compile(r"^[A-Za-z]:[\\/]")


@dataclass
class ValidationError:
    path: str
    message: str


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _tracked_files() -> list[str]:
    result = subprocess.run(
        ["git", "ls-files"],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    return [line.strip() for line in result.stdout.splitlines() if line.strip()]


def _validate_required_files(errors: list[ValidationError]) -> None:
    for relative_path in REQUIRED_FILES:
        if not (ROOT / relative_path).exists():
            errors.append(ValidationError(str(relative_path), "required file is missing"))


def _validate_readme(errors: list[ValidationError]) -> None:
    readme = _read(ROOT / "README.md")
    if REQUIRED_README_STATEMENT not in readme:
        errors.append(ValidationError("README.md", "missing required repository classification statement"))
    if REQUIRED_BOUNDARY_STATEMENT not in readme:
        errors.append(ValidationError("README.md", "missing explicit public validation boundary statement"))
    if REQUIRED_PUBLIC_VALIDATION_HEADING not in readme:
        errors.append(ValidationError("README.md", "missing required Public Validation section heading"))
    if REQUIRED_VALIDATION_COMMAND not in readme:
        errors.append(ValidationError("README.md", "missing canonical validation command"))


def _validate_validation_doc(errors: list[ValidationError]) -> None:
    text = _read(ROOT / "docs/validation.md")
    if REQUIRED_VALIDATION_COMMAND not in text:
        errors.append(ValidationError("docs/validation.md", "missing canonical validation command"))


def _validate_markdown_links(errors: list[ValidationError]) -> None:
    for tracked in _tracked_files():
        if not tracked.endswith(".md"):
            continue
        path = ROOT / tracked
        text = _read(path)
        for match in MARKDOWN_LINK_RE.finditer(text):
            target = match.group(1).strip()
            if not target or target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            if _is_local_absolute_link(target):
                errors.append(ValidationError(tracked, f"non-portable local Markdown link: {target}"))
                continue
            resolved = (path.parent / target).resolve()
            if not resolved.exists():
                errors.append(ValidationError(tracked, f"broken Markdown link: {target}"))


def _is_local_absolute_link(target: str) -> bool:
    if target.startswith("file://"):
        return True
    if WINDOWS_ABSOLUTE_LINK_RE.match(target):
        return True
    if target.startswith("/"):
        return True
    return False


def _validate_mermaid_blocks(errors: list[ValidationError]) -> None:
    for tracked in _tracked_files():
        if not tracked.endswith(".md"):
            continue
        text = _read(ROOT / tracked)
        opens = len(MERMAID_OPEN_RE.findall(text))
        closes = len(MERMAID_CLOSE_RE.findall(text))
        if opens == 0:
            continue
        if closes < opens:
            errors.append(ValidationError(tracked, "unclosed Mermaid code block"))


def _validate_manifest_references(errors: list[ValidationError]) -> None:
    manifest = _read(ROOT / "public-proof/manifest/evidence-manifest.md")
    for relative_path in INLINE_CODE_RE.findall(manifest):
        candidate = Path(relative_path)
        if "/" not in relative_path:
            continue
        if relative_path.endswith(".md") and not (ROOT / candidate).exists():
            errors.append(
                ValidationError("public-proof/manifest/evidence-manifest.md", f"missing manifest reference: {relative_path}")
            )


def _validate_synthetic_marking(errors: list[ValidationError]) -> None:
    for relative_path in (
        Path("public-proof/scenarios/evidence-gating.md"),
        Path("public-proof/scenarios/human-review-boundary.md"),
    ):
        text = _read(ROOT / relative_path)
        if "Type: synthetic public illustration" not in text:
            errors.append(ValidationError(str(relative_path), "scenario is not explicitly marked synthetic"))


def _validate_claim_statuses(errors: list[ValidationError]) -> None:
    text = _read(ROOT / "docs/claim-evidence.md")
    status_lines = [line for line in text.splitlines() if line.startswith("- `") and line.endswith("`")]
    found = {line[3:-1] for line in status_lines}
    missing = RECOGNIZED_STATUSES - found
    if missing:
        errors.append(
            ValidationError("docs/claim-evidence.md", f"missing recognized status categories: {', '.join(sorted(missing))}")
        )

    table_lines = [line for line in text.splitlines() if line.startswith("| ") and not line.startswith("| ---")]
    for line in table_lines[1:]:
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if len(cells) < 5:
            continue
        statuses = [part.strip() for part in cells[1].split(";")]
        for status in statuses:
            if status not in RECOGNIZED_STATUSES:
                errors.append(ValidationError("docs/claim-evidence.md", f"invalid claim status category: {status}"))


def _validate_prohibited_artifacts(errors: list[ValidationError]) -> None:
    for tracked in _tracked_files():
        name = Path(tracked).name.lower()
        path_lower = tracked.lower()
        for pattern in PROHIBITED_PATTERNS:
            if pattern in name or pattern in path_lower:
                errors.append(ValidationError(tracked, f"prohibited tracked runtime artifact: {tracked}"))
                break


def main() -> int:
    errors: list[ValidationError] = []
    _validate_required_files(errors)
    if errors:
        for error in errors:
            print(f"ERROR {error.path}: {error.message}")
        return 1

    _validate_readme(errors)
    _validate_validation_doc(errors)
    _validate_markdown_links(errors)
    _validate_mermaid_blocks(errors)
    _validate_manifest_references(errors)
    _validate_synthetic_marking(errors)
    _validate_claim_statuses(errors)
    _validate_prohibited_artifacts(errors)

    if errors:
        for error in errors:
            print(f"ERROR {error.path}: {error.message}")
        print(f"Validation failed with {len(errors)} error(s).")
        return 1

    print(
        "Public evidence validation passed: "
        "documentation, scenarios, manifest references, claim statuses, and tracked-artifact boundaries are consistent."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
