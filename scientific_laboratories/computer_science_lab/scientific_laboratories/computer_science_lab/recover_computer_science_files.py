
"""
DESI∞ Computer Science Laboratory
Batch 3 File Recovery Utility

Moves misplaced Batch 3 modules from the parent
scientific_laboratories directory into computer_science_lab.

Preserves existing files. Never overwrites destination files.
"""

from pathlib import Path
import json
from datetime import datetime, timezone


FILES = [
    "cyber_range_audit.py",
    "data_integrity.py",
    "digital_forensics.py",
    "distributed_job_manager.py",
    "fault_tolerance.py",
    "gpu_compute_interface.py",
    "hpc_resource_manager.py",
    "incident_response.py",
    "secure_networking.py",
    "threat_intelligence.py",
]


def recover():
    lab_dir = Path(__file__).resolve().parent
    source_dir = lab_dir.parent
    report = {
        "operation": "DESI_INFINITY_CS_FILE_RECOVERY",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "destination": str(lab_dir),
        "moved": [],
        "already_correct": [],
        "missing": [],
        "conflicts": [],
        "errors": [],
    }

    print("=" * 60)
    print("DESI∞ COMPUTER SCIENCE LAB RECOVERY")
    print("=" * 60)

    for filename in FILES:
        source = source_dir / filename
        destination = lab_dir / filename

        try:
            if destination.is_file():
                report["already_correct"].append(filename)
                print(f"[ALREADY IN LAB] {filename}")
                continue

            if not source.is_file():
                report["missing"].append(filename)
                print(f"[NOT FOUND] {filename}")
                continue

            if destination.exists():
                report["conflicts"].append(filename)
                print(f"[CONFLICT - PRESERVED] {filename}")
                continue

            source.rename(destination)

            if destination.is_file() and not source.exists():
                report["moved"].append(filename)
                print(f"[RECOVERED] {filename}")
            else:
                report["errors"].append(filename)
                print(f"[VERIFY FAILED] {filename}")

        except OSError as exc:
            report["errors"].append({
                "file": filename,
                "error": str(exc)
            })
            print(f"[ERROR] {filename}: {exc}")

    report_path = lab_dir / "recovery_report.json"

    try:
        report_path.write_text(
            json.dumps(report, indent=2),
            encoding="utf-8"
        )
    except OSError as exc:
        print(f"[REPORT ERROR] {exc}")

    print("\n" + "=" * 60)
    print("RECOVERY SUMMARY")
    print("=" * 60)
    print("Moved:", len(report["moved"]))
    print("Already correct:", len(report["already_correct"]))
    print("Missing:", len(report["missing"]))
    print("Conflicts:", len(report["conflicts"]))
    print("Errors:", len(report["errors"]))
    print("Report:", report_path)
    print("=" * 60)

    return report


if __name__ == "__main__":
    recover()
