"""
__author__ = 'Dexter-Dong191'
__time__ = '2021/8/1 8:15 下午'
"""

import pytest


@pytest.mark.parametrize("name", ["赫敏", '哈利'])
def test_demo(name, getoption):
    env, datas = getoption
    print(name)
    print("打印环境：" + env)
    print("数据：" + str(datas))
    print("demo")
