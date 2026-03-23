"""
__author__ = 'Dexter-Dong191'
__time__ = '2021/8/1 9:53 下午'
"""
import pytest


@pytest.mark.parametrize("name", ["赫敏", '哈利'])
def test_demo(name):
    print(name)
