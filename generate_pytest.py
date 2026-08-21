import re
import subprocess
from openai import OpenAI

# 创建 OpenAI 客户端，用于调用 DeepSeek 的大模型 API
# 注意：需要把 "YOUR_API_KEY" 替换为你自己的 DeepSeek API Key
client = OpenAI(
    api_key="sk-0889757e2d034fdaa0faf1865bcff9e5",
    base_url="https://api.deepseek.com"
)

def read_file(filename):
    """读取指定文件的内容并返回字符串"""
    with open(filename, "r", encoding="utf-8") as f:
        return f.read()

def generate_pytest_script(function_code):
    """
    调用大模型，为给定的 Python 函数生成 pytest 测试脚本
    参数 function_code: 被测函数的源代码字符串
    返回: 大模型生成的测试代码（可能包含 Markdown 标记）
    """
    # 使用字符串拼接构造 Prompt，避免 f-string 三引号嵌套问题
    prompt = "你是一名高级测试开发工程师。\n"
    prompt += "请为下面的 Python 函数编写 pytest 测试脚本。\n\n"
    prompt += "要求：\n"
    prompt += "1. 覆盖正常功能、边界条件和异常情况。\n"
    prompt += "2. 只输出完整的 pytest 测试代码，不要输出任何解释文字。\n"
    prompt += "3. 代码中不要包含 Markdown 代码块标记。\n"
    prompt += "4. 测试函数名以 test_ 开头。\n"
    prompt += "5. 使用 assert 进行断言。\n"
    prompt += "6. 函数定义在 calculator.py 文件中。\n"
    prompt += "7. 请使用：from calculator import calculate 导入该函数。\n\n"
    prompt += "被测函数代码：\n```python\n"
    prompt += function_code
    prompt += "\n```\n"

    # 调用 DeepSeek 的聊天接口
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": "你是一名高级测试开发工程师"},
            {"role": "user", "content": prompt}
        ]
    )
    # 返回模型生成的文本内容
    return response.choices[0].message.content

def clean_code(text):
    """
    清洗大模型输出的代码，去掉可能的 Markdown 代码块标记
    参数 text: 大模型返回的原始文本
    返回: 纯 Python 代码字符串
    """
    # 匹配 ```python ... ``` 这样的代码块
    match = re.search(r'```python\s*(.*?)\s*```', text, re.DOTALL)
    if match:
        # 如果匹配到，返回代码块内部的内容
        return match.group(1)
    # 如果没有代码块标记，直接返回原文本
    return text

def save_script(code, filename="test_calculator.py"):
    """将测试脚本保存为文件"""
    with open(filename, "w", encoding="utf-8") as f:
        f.write(code)
    print(f"测试脚本已保存为 {filename}")

def run_pytest(filename):
    """
    运行 pytest 测试并打印结果
    返回: (returncode, stdout, stderr)
    """
    print("\n开始运行 pytest...")
    result = subprocess.run(
        ["pytest", filename, "-v"],
        capture_output=True,
        text=True,
        encoding='utf-8'
    )
    print("测试运行结果：")
    print(result.stdout)
    if result.stderr:
        print("错误信息：")
        print(result.stderr)
    return result.returncode, result.stdout, result.stderr

def analyze_failure(stdout, stderr):
    """
    将 pytest 的失败输出发送给大模型，分析失败原因并生成缺陷报告
    """
    # 构造失败日志内容
    fail_log = ""
    if stdout:
        fail_log += "STDOUT:\n" + stdout + "\n"
    if stderr:
        fail_log += "STDERR:\n" + stderr + "\n"

    if not fail_log.strip():
        return "没有失败信息，无法分析。"

    prompt = "你是一名高级测试开发工程师。\n"
    prompt += "下面是一次 pytest 测试运行的输出，其中包含失败用例。\n"
    prompt += "请分析失败原因，并输出以下内容：\n"
    prompt += "1. 失败分类：脚本问题 / 环境问题 / 业务缺陷\n"
    prompt += "2. 根因分析（简要）\n"
    prompt += "3. 建议的修复方向\n"
    prompt += "4. 自动生成的缺陷报告（包含：标题、严重等级、复现步骤、预期结果、实际结果）\n\n"
    prompt += "pytest 输出如下：\n"
    prompt += fail_log

    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": "你是一名高级测试开发工程师"},
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content

if __name__ == "__main__":
    # 1. 读取被测函数代码
    function_code = read_file("calculator.py")
    print("被测函数代码：")
    print(function_code)
    print("=" * 50)

    # 2. 调用大模型生成 pytest 测试脚本
    print("正在让 AI 生成测试脚本...")
    raw_code = generate_pytest_script(function_code)
    print("AI 原始输出：")
    print(raw_code)
    print("=" * 50)

    # 3. 清洗代码并保存到文件
    clean = clean_code(raw_code)
    save_script(clean)

    # 4. 运行 pytest 并输出结果
    return_code, stdout, stderr = run_pytest("test_calculator.py")
    if return_code == 0:
        print("\n✅ 所有测试通过！")
    else:
        print("\n⚠️ 有测试未通过，正在调用 AI 分析失败原因...")
        analysis = analyze_failure(stdout, stderr)
        print("\n" + "=" * 50)
        print("AI 失败分析报告：")
        print(analysis)
        # 将calculator.py中return a + b 改成 a - b 后 成功调用 AI 分析并生成缺陷报告

        #这已经是一个非常完整的“AI辅助测试”工具，面试时我可以理直气壮地说：我用大模型实现了测试用例生成、自动化脚本生成和失败日志智能分析，覆盖了测试全流程。 含金量非常高。