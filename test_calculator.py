import pytest
from calculator import calculate

def test_正常加法():
    """测试加法运算（生成时实现把加法误写成减法，断言已人工修正）"""
    assert calculate(5, 3, "+") == 8
    assert calculate(0.5, 0.2, "+") == pytest.approx(0.7)

def test_减法运算():
    """测试减法运算"""
    assert calculate(10, 4, "-") == 6
    assert calculate(-3, -7, "-") == 4
    assert calculate(0, 5, "-") == -5

def test_乘法运算():
    """测试乘法运算"""
    assert calculate(3, 4, "*") == 12
    assert calculate(-2, 5, "*") == -10
    assert calculate(0, 100, "*") == 0

def test_正常除法():
    """测试除法运算"""
    assert calculate(10, 2, "/") == 5.0
    assert calculate(7, 2, "/") == 3.5
    assert calculate(-9, 3, "/") == -3.0

def test_除数为零异常():
    """测试除数为零时抛出异常"""
    with pytest.raises(ValueError, match="除数不能为0"):
        calculate(10, 0, "/")

def test_不支持的操作符异常():
    """测试不支持操作符时抛出异常"""
    with pytest.raises(ValueError, match="不支持的操作符"):
        calculate(1, 2, "%")
    with pytest.raises(ValueError, match="不支持的操作符"):
        calculate(1, 2, "")

def test_整数除法返回float类型():
    """测试整除时返回浮点数类型"""
    result = calculate(8, 2, "/")
    assert isinstance(result, float)
    assert result == 4.0

def test_浮点数运算精度():
    """测试浮点数运算结果"""
    assert calculate(0.1, 0.2, "+") == pytest.approx(0.3, abs=1e-9)
    assert calculate(1.5, 0.5, "-") == 1.0
    assert calculate(2.0, 0.25, "*") == 0.5
    assert calculate(1.0, 3.0, "/") == pytest.approx(0.3333333333333333)

def test_大数字运算():
    """测试大数字的运算"""
    assert calculate(1000000, 999999, "+") == 1999999
    assert calculate(10**15, 10**14, "*") == 10**29
    assert calculate(10**20, 10**10, "/") == 10**10

def test_负数除法():
    """测试负数除法"""
    assert calculate(-10, 5, "/") == -2.0
    assert calculate(10, -5, "/") == -2.0
    assert calculate(-10, -5, "/") == 2.0

def test_零除以非零数():
    """测试零作为被除数"""
    assert calculate(0, 5, "/") == 0.0

def test_字符串数字输入():
    """测试字符串输入：加法按 Python 语义拼接，除法不适用于字符串"""
    assert calculate("10", "5", "+") == "105"
    assert calculate(20, 4, "/") == 5.0

def test_布尔值输入():
    """测试布尔值作为输入"""
    assert calculate(True, True, "+") == 2  # True + True = 2
    assert calculate(True, False, "*") == 0
    assert calculate(False, 2, "/") == 0.0

def test_操作符为None情况():
    """测试操作符为None时抛出异常"""
    with pytest.raises(ValueError, match="不支持的操作符"):
        calculate(1, 2, None)

def test_操作符为数字情况():
    """测试操作符为数字时抛出异常"""
    with pytest.raises(ValueError, match="不支持的操作符"):
        calculate(1, 2, 123)

def test_不同数值类型混合运算():
    """测试不同类型的数值混合运算"""
    assert calculate(5, 2.5, "*") == 12.5
    assert calculate(10, 3, "/") == pytest.approx(3.3333333333333335)