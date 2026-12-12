from pathlib import Path
import sys


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python Atlas/scripts/check_github_pdf.py <path/to/file.pdf>")
        return
    p = Path(sys.argv[1])
    size_mib = p.stat().st_size / (1024 * 1024)
    print(f"File: {p} | Size: {size_mib:.2f} MiB")
    if size_mib <= 25:
        print("Status: OK for GitHub browser upload (<= 25 MiB) and standard git push.")
    elif size_mib <= 100:
        print("Status: Too large for browser upload (> 25 MiB); use git push (warn > 50 MiB).")
    else:
        print("Status: Exceeds 100 MiB standard Git limit; use Git LFS or a GitHub Release.")


if __name__ == "__main__":
    main()
