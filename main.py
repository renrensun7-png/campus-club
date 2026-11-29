from orchestrator import run_agent

if __name__ == "__main__":
    while True:
        query = input("\n请输入：")
        if query.lower() in ["exit", "quit"]:
            break

        result = run_agent(query)
        print(f"\n[最终回答] {result}")
