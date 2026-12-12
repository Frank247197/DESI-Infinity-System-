from wiring_pipeline import AtlasWiringPipeline


def main() -> None:
    pipe = AtlasWiringPipeline()
    result = pipe.run_task("Verify Atlas v6.2.0 end-to-end wiring")
    print(f"AI: {result['ai']} | Version: {result['version']} | Passed: {result['evaluation']['passed']}")


if __name__ == "__main__":
    main()
