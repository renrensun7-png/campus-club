from config import client

def classify_task(user_input):
    prompt = f"""
    Classify into: weather / math / general

    Input: {user_input}
    Only return category.
    """

    res = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
    )

    return res.choices[0].message.content.strip()


def reasoning(user_input, task_type):
    prompt = f"""
    User: {user_input}
    Task: {task_type}

    Decide whether to use tool.

    Tools:
    - get_weather(city)
    - calculate(expression)

    If tool needed return JSON:
    {{"tool":"xxx","args":{{}}}}

    Otherwise directly answer.
    """

    res = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": prompt}],
    )

    return res.choices[0].message.content.strip()


def summarize(user_input, tool_result):
    prompt = f"""
    User question: {user_input}
    Tool result: {tool_result}

    Give final answer.
    """

    res = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": prompt}],
    )

    return res.choices[0].message.content.strip()
