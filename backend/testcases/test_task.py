import requests


class TestTask:
    def setup_class(self):
        self.url = "http://127.0.0.1:5000/task"

    def test_get_task(self):
        r = requests.get(self.url)
        assert r.status_code

    def test_post_task(self):
        # 执行哪些用例
        # 因为执行的用例一定是一条或一条以上，所以
        data = [{"nodeid": "test_tag.py"}]
        r = requests.post(self.url, json=data)
        assert r.status_code
