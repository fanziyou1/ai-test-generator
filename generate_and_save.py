import json
import re
from openai import OpenAI

client = OpenAI(
    api_key="sk-0889757e2d034fdaa0faf1865bcff9e5",
    base_url="https://api.deepseek.com"
)

def generate_test_cases(requirement: str):
    prompt = f"""
你是一名资深软件测试工程师。
请根据以下需求生成5条测试用例。
需求：{requirement}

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
    return response.choices[0].message.content

def parse_json(text: str):
    # 如果 AI 输出了 ```json ... ``` 代码块，提取其中的 JSON 部分
    match = re.search(r'```json\s*(.*?)\s*```', text, re.DOTALL)
    if match:
        text = match.group(1)
    else:
        # 如果没有代码块，尝试直接找 [ 到 ] 的部分
        start = text.find('[')
        end = text.rfind(']')
        if start != -1 and end != -1:
            text = text[start:end+1]
    return json.loads(text)

def save_cases(cases, filename="test_cases.json"):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(cases, f, ensure_ascii=False, indent=2)
    print(f"已保存 {len(cases)} 条测试用例到 {filename}")

if __name__ == "__main__":
    requirement = input("请输入需求描述：")
    raw = generate_test_cases(requirement)
    print("AI 原始输出：")
    print(raw)
    print("\n--- 解析结果 ---")
    try:
        cases = parse_json(raw)
        print(json.dumps(cases, ensure_ascii=False, indent=2))
        save_cases(cases)
    except Exception as e:
        print("解析失败，错误信息：", e)