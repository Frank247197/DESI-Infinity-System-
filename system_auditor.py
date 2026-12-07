"""DESI Infinity System - Automated Code Auditor & Fixer (v6.2.0).

Scans the directory for Python files, automatically fixes version numbers
to 6.2.0, and reports on missing system standards (like self-tests).
"""
from __future__ import annotations
import logging
import re
from pathlib import Path

VERSION = "6.2.0"
logger = logging.getLogger(__name__)

class CodeAuditor:
    def __init__(self, target_dir: str = ".") -> None:
        self.target_dir = Path(target_dir)
        self.report = {"fixed": [], "warnings": [], "total_scanned": 0}

    def audit_and_fix(self) -> dict:
        for py_file in self.target_dir.glob("*.py"):
            if py_file.name in ("system_auditor.py", "__init__.py"):
                continue
                
            self.report["total_scanned"] += 1
            content = py_file.read_text(encoding="utf-8")
            original_content = content

            # 1. Automatically fix VERSION = "6.1" to VERSION = "6.2.0"
            # Matches VERSION = "6.1", VERSION = '6.1', VERSION="6.1", etc.
            version_pattern = r'VERSION\s*=\s*["\']6\.1[^"\']*["\']'
            if re.search(version_pattern, content):
                content = re.sub(version_pattern, f'VERSION = "{VERSION}"', content)
                self.report["fixed"].append(f"{py_file.name}: Updated version to 6.2.0")

            # 2. Warn if SYSTEM_NAME is missing
            if "SYSTEM_NAME" not in content and "DESI" not in py_file.name:
                self.report["warnings"].append(f"{py_file.name}: Missing SYSTEM_NAME")

            # 3. Warn if self_test is missing (excluding system_auditor itself)
            if "def self_test()" not in content and not py_file.name.startswith("__"):
                self.report["warnings"].append(f"{py_file.name}: Missing self_test() function")

            # Save the file if changes were made
            if content != original_content:
                py_file.write_text(content, encoding="utf-8")

        return self.report

def self_test() -> bool:
    # Creates a dummy file, runs the auditor, and checks if it fixed it.
    import tempfile, os
    with tempfile.TemporaryDirectory() as tmpdir:
        dummy = Path(tmpdir) / "test_module.py"
        dummy.write_text('VERSION = "6.1"\nprint("hello")', encoding="utf-8")
        
        auditor = CodeAuditor(tmpdir)
        report = auditor.audit_and_fix()
        
        fixed_content = dummy.read_text(encoding="utf-8")
        assert 'VERSION = "6.2.0"' in fixed_content
        assert 'VERSION = "6.1"' not in fixed_content
        assert len(report["fixed"]) == 1
        print("system_auditor: OK")
        return True

if __name__ == "__main__":
    # Standard self-test
    if self_test():
        print("\n--- Starting Full Project Audit ---")
        auditor = CodeAuditor(".")
        report = auditor.audit_and_fix()
        
        print(f"Scanned: {report['total_scanned']} files.")
        print(f"\n✅ Auto-fixed {len(report['fixed'])} files:")
        for fix in report['fixed']:
            print(f"  - {fix}")
            
        print(f"\n⚠️  Warnings ({len(report['warnings'])} files need manual attention):")
        for warning in report['warnings'][:20]: # Show first 20
            print(f"  - {warning}")
        if len(report['warnings']) > 20:
            print(f"  ... and {len(report['warnings']) - 20} more.")
