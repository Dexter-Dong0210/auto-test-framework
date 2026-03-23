"""
__author__ = 'Dexter-Dong191'
__time__ = '2021/8/1 8:19 下午'
"""
from typing import Optional

# pytest 会首先加载 conftest.py 文件
# # setup.py hook 函数。 pytest 预留的一个接口（步骤）
import pytest
import yaml


def pytest_runtest_setup(item: "Item") -> None:
    print("setup.py.....")


# teardown Hook函数
def pytest_runtest_teardown(item: "Item", nextitem: Optional["Item"]) -> None:
    print("teardown....")


# 收集完测试用例被调用，名字是固定，参数也是固定的
# def pytest_collection_modifyitems(
#     session: "Session", config: "Config", items: List["Item"]
# ) -> None:
#     print("收集所有的测试用例.....")
#     print(items)
#     # items 代表 所有的测试用例的列表
#     for item in items:
#         # 用例的名字
#         item.name = item.name.encode('utf-8').decode('unicode-escape')
#         # 用例的路径
#         item._nodeid = item.nodeid.encode('utf-8').decode('unicode-escape')
#         if 'login' in item.name:
#             item.add_marker(pytest.mark.login)
#     print("收集所有的测试用例over.....")
#     items.reverse()
# ----------------------------
# 添加 命令行参数

def pytest_addoption(parser):
    # 创建或者获取命令行参数组
    mygroup = parser.getgroup("Dexter-Dong191")  # group 将下面所有的 option都展示在这个group下。
    mygroup.addoption("--env",  # 注册一个命令行选项
                      default='test',  # 参数的默认值
                      dest='env',  # 存储的变量
                      help='set your run env'  # 帮助提示 参数的描述信息
                      )


# 如何针对传入的不同参数完成不同的逻辑 处理？ 创建一个fixture，
@pytest.fixture(scope='session')
def getoption(request):
    myenv = request.config.getoption("--env")
    if myenv == 'test':
        datapath = "./datas/test/data.yml"
    elif myenv == 'dev':
        datapath = "./datas/dev/data.yml"

    with open(datapath) as f:
        datas = yaml.safe_load(f)
    return myenv, datas
