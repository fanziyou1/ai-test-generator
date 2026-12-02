# AI 辅助测试工具（个人项目）

用 DeepSeek + pytest 把「读源码 → 生成测试 → 执行 → 失败分析」串成一条命令行走通，用来验证 AI 在测试环节能做到什么、又会在哪里出错。

## 功能

- `generate_pytest.py`：读取 `calculator.py`，让模型生成 pytest 脚本；用正则清洗 Markdown 围栏后落盘；执行 `pytest -v`；若有失败，把输出回传模型，产出失败分类（脚本问题 / 环境问题 / 业务缺陷）、根因、修复方向和结构化缺陷报告。
- `generate_and_save.py`：输入需求描述，生成 5 条结构化测试用例（JSON：标题、前置条件、步骤、预期结果、优先级、类型）。
- `test_cases.json`：后者的示例输出（注册功能）。

## 环境

```bash
pip install -r requirements.txt
```

```bash
# PowerShell
$env:DEEPSEEK_API_KEY="sk-..."

# cmd
set DEEPSEEK_API_KEY=sk-...

# macOS / Linux
export DEEPSEEK_API_KEY=sk-...
```

## 运行

```bash
python generate_pytest.py      # 会调用 API，并覆盖 test_calculator.py
python generate_and_save.py    # 交互输入需求
pytest test_calculator.py      # 只跑当前样例，不调用 API
```

> 仓库不包含任何密钥，`llm_client.py` 只从 `DEEPSEEK_API_KEY` 读取。

## 一个真实的坑

`test_calculator.py` 里的 16 条用例由模型生成。生成时 `calculator.py` 的加法被误写成了减法，模型把这个错误行为当成了预期，写出 `assert calculate(5, 3, "+") == 2` 这样的断言。恢复正确实现后，5 条用例失败；人工把断言改成正确预期后 16 条全过。

结论：AI 生成的断言必须人工复核——它能覆盖场景，但分不清「当前行为」和「正确行为」。

## 结构

```
.
├── llm_client.py          # 从环境变量创建 DeepSeek 客户端
├── generate_pytest.py     # 生成 pytest 脚本 → 执行 → 失败分析
├── generate_and_save.py   # 需求 → JSON 测试用例
├── calculator.py          # 被测样例
├── test_calculator.py     # 模型生成的样例用例（已人工修正断言）
└── test_cases.json        # 示例用例输出
```
