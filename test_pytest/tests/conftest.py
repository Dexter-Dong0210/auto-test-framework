import threading
import time
from typing import List

import pytest
import requests


@pytest.fixture()
def get_unique_name():
    # 获取时间戳
    tag_name = str(time.time()) + threading.currentThread().name
    return tag_name


# 改写 pytest_collection_modifyitems hook 函数，
# 收集上来所有的测试用例之后，修改items的方法
# 一般hook 会放在conftest.py 文件中，
def pytest_collection_modifyitems(
        session: "Session", config: "Config", items: List["Item"]
) -> None:
    for item in items:
        data = {
            "node_id": item.nodeid,
            "remark": item.fspath.strpath
        }
        r = requests.post("http://127.0.0.1:5000/testcase", json=data)
        print(r.json())
        # print("node_id ===>",item.nodeid)
        # print("remark ===>",item.fspath.strpath)
