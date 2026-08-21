def calculate(a, b, op):
    """一个简单的计算器函数，支持 + - * /"""
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        if b == 0:
            raise ValueError("除数不能为0")
        return a / b
    else:
        raise ValueError("不支持的操作符")
    #将calculator.py中return a + b 改成 a - b 后 成功调用 AI 分析并生成缺陷报告