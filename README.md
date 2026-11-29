# campus-club · Multi-Agent MVP

一个最小的多智能体演示：分类 → 推理决策 → 调工具 → 汇总回答。

## 流程

1. `classify_task`（gpt-4o-mini）把输入分类：weather / math / general
2. `reasoning`（gpt-4o）判断要不要调工具，需要就返回 JSON
3. `orchestrator` 执行工具，再由 `summarize`（gpt-4o）给出最终回答

## 工具

- `get_weather(city)`：天气查询（示例实现）
- `calculate(expression)`：数学计算

## 运行

```bash
pip install -r requirements.txt
export OPENAI_API_KEY=你的 key
python main.py
```

输入问题后按回车，输入 `exit` 退出。原始打包文件见 `multi_agent_mvp.zip`（2026-04-30 首次上传）。
