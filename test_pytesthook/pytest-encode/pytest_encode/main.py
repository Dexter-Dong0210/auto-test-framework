"""
__author__ = 'Dexter-Dong191'
__time__ = '2021/8/1 9:40 下午'
"""
# 收集完测试用例被调用，名字是固定，参数也是固定的
from typing import List

import pytest


def pytest_collection_modifyitems(
        session: "Session", config: "Config", items: List["Item"]
) -> None:
    print("收集所有的测试用例.....")
    print(items)
    # items 代表 所有的测试用例的列表
    for item in items:
        # 用例的名字
        item.name = item.name.encode('utf-8').decode('unicode-escape')
        # 用例的路径
        item._nodeid = item.nodeid.encode('utf-8').decode('unicode-escape')
        if 'login' in item.name:
            item.add_marker(pytest.mark.login)
    print("收集所有的测试用例over.....")
    items.reverse()
