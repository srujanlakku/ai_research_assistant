from src.core.orchestrator import run_pipeline

if __name__ == "__main__":
    query = "give me english alphabets"
    result = run_pipeline(query)

    print("\n===== FINAL OUTPUT =====\n")
    for k, v in result.items():
        print(f"\n--- {k.upper()} ---\n{v}")
