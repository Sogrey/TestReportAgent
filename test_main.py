"""
 由测试框架自动执行
"""
import pytest
import pandas
from agent import testingAgent

#读取excel文件中的内容，每行是一个字典
all_case = pandas.read_excel('测试用例.xlsx').to_dict('records')

@pytest.mark.parametrize('case', all_case)
@pytest.mark.asyncio
async def test_case(case):
    """
    基础测试用例
    """
    print("开始执行测试用例")
    print(case)

    result = await testingAgent(case['用例描述'])
    
    # 处理可能返回 None 的情况
    assert result is not None, "testingAgent 返回了 None"
    assert case['期望结果'] in result

# 如果需要参数化测试，可以使用：
# @pytest.fixture
# def case_dict():
#     return {"test_data": "sample"}
# 
# def test_case_with_fixture(case_dict):
#     print(f"开始执行测试用例: {case_dict}")
#     assert case_dict is not None