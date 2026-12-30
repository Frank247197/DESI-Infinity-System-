"""Defensive software assurance checks for source files."""

import ast
import hashlib
from pathlib import Path


class SoftwareAssurance:

    DANGEROUS_CALLS = {
        "eval",
        "exec",
        "compile",
    }

    @staticmethod
    def inspect_python(source):
        if not isinstance(source, str):
            raise TypeError("Source must be text.")

        findings = []

        try:
            tree = ast.parse(source)
        except SyntaxError as exc:
            return {
                "valid_syntax": False,
                "findings": [{
                    "type": "SYNTAX_ERROR",
                    "line": exc.lineno,
                    "message": exc.msg,
                }],
            }

        for node in ast.walk(tree):
            if isinstance(node, ast.Call):
                if isinstance(node.func, ast.Name):
                    if node.func.id in SoftwareAssurance.DANGEROUS_CALLS:
                        findings.append({
                            "type": "DYNAMIC_EXECUTION",
                            "line": node.lineno,
                            "message": (
                                f"Review use of {node.func.id}."
                            ),
                        })

                if isinstance(node.func, ast.Attribute):
                    if node.func.attr in {"shell", "Popen", "system"}:
                        findings.append({
                            "type": "PROCESS_EXECUTION",
                            "line": node.lineno,
                            "message": (
                                "Review process execution and input handling."
                            ),
                        })

        return {
            "valid_syntax": True,
            "findings": findings,
            "review_required": bool(findings),
        }

    @staticmethod
    def fingerprint(path):
        path = Path(path)

        digest = hashlib.sha256()

        with path.open("rb") as file:
            for chunk in iter(lambda: file.read(65536), b""):
                digest.update(chunk)

        return digest.hexdigest()

    @staticmethod
    def inspect_file(path):
        path = Path(path)

        if path.suffix != ".py":
            raise ValueError("Only Python source files are supported.")

        source = path.read_text(encoding="utf-8")
        report = SoftwareAssurance.inspect_python(source)

        report["file"] = str(path)
        report["sha256"] = SoftwareAssurance.fingerprint(path)

        return report

    def health_check(self):
        return self.inspect_python("x = 1")["valid_syntax"]
