from __future__ import annotations

import ast
import json
import re
import shutil
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path


SYSTEM_NAME = "DESI∞ INFINITY SYSTEM"
SUBSYSTEM_NAME = "ATLAS Medical Intelligence"
LOCKED_VERSION = "V6.2.0"

CONTENT_REPLACEMENT_RULES: list[tuple[re.Pattern[str], str]] = [
    (re.compile(r"\bDESI\s*Infinity\b", re.IGNORECASE), "DESI∞ INFINITY SYSTEM"),
    (re.compile(r"\bDESI_INFINITY_V\d+\.\d+\.\d+\b", re.IGNORECASE), "DESI∞ INFINITY SYSTEM V6.2.0"),
    (re.compile(r"\bv\d+\.\d+\.\d+\b"), "V6.2.0"),
    (re.compile(r"\bV(?!6\.2\.0)\d+\.\d+\.\d+\b"), "V6.2.0"),
]

FILENAME_REPLACEMENT_RULES: list[tuple[re.Pattern[str], str]] = [
    (re.compile(r"v\d+_\d+_\d+", re.IGNORECASE), "v6_2_0"),
    (re.compile(r"v\d+\.\d+\.\d+", re.IGNORECASE), "v6.2.0"),
    (re.compile(r"\s+"), "_"),
]

TARGET_EXTENSIONS = {".py", ".json", ".yaml", ".yml", ".toml", ".md"}
IGNORED_DIRS = {".git", "__pycache__", ".pytest_cache", ".venv", "venv", ".auto_fix_backups"}


@dataclass
class FileFixResult:
    original_path: str
    final_path: str
    status: str
    changes: list[str] = field(default_factory=list)
    backup_path: str | None = None
    notes: str = ""


class DesiAutoFileCorrector:
    def __init__(self, root_dir: str = "DESI_INFINITY_SYSTEM", dry_run: bool = False):
        self.system_name = SYSTEM_NAME
        self.intelligence = SUBSYSTEM_NAME
        self.version = LOCKED_VERSION
        self.root_dir = Path(root_dir)
        self.dry_run = dry_run
        self.backup_root = self.root_dir / ".auto_fix_backups"

    def _backup_file(self, file_path: Path) -> Path:
        timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        rel = file_path.relative_to(self.root_dir)
        dest = self.backup_root / timestamp / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(file_path, dest)
        return dest

    def _normalize_filename(self, name: str) -> str:
        fixed = name
        for pattern, replacement in FILENAME_REPLACEMENT_RULES:
            fixed = pattern.sub(replacement, fixed)
        return fixed

    def _check_python_syntax(self, source: str, filename: str) -> tuple[bool, str]:
        try:
            ast.parse(source, filename=filename)
            return True, ""
        except SyntaxError as exc:
            return False, f"SyntaxError at line {exc.lineno}: {exc.msg}"

    def process_file(self, file_path: Path) -> FileFixResult:
        raw_text = file_path.read_text(encoding="utf-8", errors="replace")
        stripped = raw_text.strip()

        if not stripped and file_path.name != "__init__.py":
            return FileFixResult(
                original_path=str(file_path),
                final_path=str(file_path),
                status="empty_flagged",
                notes="Empty file detected; violates DESI∞ V6.2.0 non-empty module rule.",
            )

        updated_text = raw_text
        changes: list[str] = []

        for pattern, replacement in CONTENT_REPLACEMENT_RULES:
            new_text, count = pattern.subn(replacement, updated_text)
            if count > 0:
                changes.append(f"Content: replaced {count}x '{pattern.pattern}' -> '{replacement}'")
                updated_text = new_text

        if file_path.suffix == ".py" and updated_text and not updated_text.endswith("\n"):
            updated_text += "\n"
            changes.append("Content: normalized trailing newline")

        if file_path.suffix == ".py":
            valid_py, err_msg = self._check_python_syntax(updated_text, str(file_path))
            if not valid_py:
                return FileFixResult(
                    original_path=str(file_path),
                    final_path=str(file_path),
                    status="syntax_error",
                    changes=changes,
                    notes=err_msg,
                )

        new_name = self._normalize_filename(file_path.name)
        target_path = file_path.with_name(new_name)
        renamed = target_path != file_path
        if renamed:
            changes.append(f"Filename: '{file_path.name}' -> '{new_name}'")

        if not changes:
            return FileFixResult(original_path=str(file_path), final_path=str(file_path), status="clean")

        backup_str = None
        if not self.dry_run:
            backup_path = self._backup_file(file_path)
            backup_str = str(backup_path)
            if updated_text != raw_text:
                file_path.write_text(updated_text, encoding="utf-8")
            if renamed and not target_path.exists():
                file_path.rename(target_path)

        status = "renamed_and_corrected" if (renamed and updated_text != raw_text) else ("renamed" if renamed else "corrected")
        return FileFixResult(
            original_path=str(file_path),
            final_path=str(target_path),
            status=status,
            changes=changes,
            backup_path=backup_str,
            notes="Dry run preview only." if self.dry_run else "Applied and backed up.",
        )

    def run(self) -> dict[str, object]:
        if not self.root_dir.exists():
            return {
                "system": self.system_name,
                "intelligence": self.intelligence,
                "version": self.version,
                "error": f"Directory not found: {self.root_dir}",
            }

        results: list[FileFixResult] = []
        for path in sorted(self.root_dir.rglob("*")):
            if any(part in IGNORED_DIRS for part in path.parts):
                continue
            if path.is_file() and path.suffix in TARGET_EXTENSIONS:
                results.append(self.process_file(path))

        return {
            "system": self.system_name,
            "intelligence": self.intelligence,
            "version": self.version,
            "dry_run": self.dry_run,
            "total_scanned": len(results),
            "modified_count": sum(1 for r in results if r.status in {"corrected", "renamed", "renamed_and_corrected"}),
            "clean_count": sum(1 for r in results if r.status == "clean"),
            "syntax_errors": sum(1 for r in results if r.status == "syntax_error"),
            "empty_flagged": sum(1 for r in results if r.status == "empty_flagged"),
            "details": [
                {
                    "original": r.original_path,
                    "final": r.final_path,
                    "status": r.status,
                    "changes": r.changes,
                    "backup": r.backup_path,
                    "notes": r.notes,
                }
                for r in results
                if r.status != "clean"
            ],
        }


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="DESI∞ INFINITY SYSTEM V6.2.0 Automated File & Name Self-Corrector")
    parser.add_argument("--root", default="DESI_INFINITY_SYSTEM", help="Root directory to scan")
    parser.add_argument("--dry-run", action="store_true", help="Preview changes without modifying files")
    args = parser.parse_args()

    report = DesiAutoFileCorrector(root_dir=args.root, dry_run=args.dry_run).run()
    print(json.dumps(report, indent=2, ensure_ascii=False))
