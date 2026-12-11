from pathlib import Path

REMAINING_DIRS = [
    "Atlas/atlas_workspace/knowledge/medical_knowledge",
    "Atlas/atlas_workspace/knowledge/genetics",
    "Atlas/atlas_workspace/knowledge/biomedical_research",
    "Atlas/atlas_workspace/evidence/clinical",
    "Atlas/atlas_workspace/evidence/experimental",
    "Atlas/atlas_workspace/evidence/speculative",
    "Atlas/atlas_workspace/reports/research_reports",
    "Atlas/atlas_workspace/reports/system_reports",
    "Atlas/atlas_workspace/reports/evaluation_reports",
    "Atlas/atlas_workspace/models/approved_models",
    "Atlas/atlas_workspace/models/experimental_models",
    "Atlas/atlas_workspace/cache",
    "Atlas/docs/architecture",
    "Atlas/docs/installation",
    "Atlas/docs/environment_guides",
    "Atlas/docs/safety_and_ethics",
    "Atlas/docs/API_documentation",
    "Atlas/docs/inspector_documentation",
]


def main() -> None:
    for folder in REMAINING_DIRS:
        Path(folder).mkdir(parents=True, exist_ok=True)
    print("Atlas v6.2.0 remaining directories created.")


if __name__ == "__main__":
    main()
