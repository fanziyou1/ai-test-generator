from openai import OpenAI

client = OpenAI(
    api_key="sk-0889757e2d034fdaa0faf1865bcff9e5",
    base_url="https://api.deepseek.com"
)

prompt = """
你是一名资深软件测试工程师。
请根据以下需求生成3条测试用例。

需求：登录功能

要求：
1. 输出格式必须是JSON数组。
2. 每个测试用例包含以下字段：用例标题、前置条件、测试步骤、预期结果、优先级、用例类型。
3. 用例类型包括：功能、边界、异常。
4. 只输出JSON，不要输出任何其他解释。
"""

response = client.chat.completions.create(
    model="deepseek-chat",
    messages=[
        {"role": "system", "content": "你是一名资深软件测试工程师"},
        {"role": "user", "content": prompt}
    ]
)

print(response.choices[0].message.content)