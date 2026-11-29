import json
from models import classify_task, reasoning, summarize
from tools import TOOLS

def run_agent(user_input):
    print(f"\n[输入] {user_input}")

    task = classify_task(user_input)
    print(f"[分类] {task}")

    decision = reasoning(user_input, task)
    print(f"[决策] {decision}")

    if decision.startswith("{"):
        try:
            data = json.loads(decision)
            tool_name = data["tool"]
            args = data["args"]

            if tool_name in TOOLS:
                result = TOOLS[tool_name](**args)
            else:
                result = "unknown tool"

        except Exception as e:
            result = f"error: {e}"

        print(f"[工具结果] {result}")

        final = summarize(user_input, result)
        return final

    else:
        return decision
