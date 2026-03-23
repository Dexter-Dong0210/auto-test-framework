"""
测试任务相关接口
"""
from flask import request
from flask_restful import Resource

from backend.models.task_model import Task
from backend.server import db
from backend.utils.jenkins_utils import JenkinsUtils
from backend.utils.log_util import logger


class TaskServer(Resource):

    def get(self):
        task_list = Task.query.all()
        # [dict]
        task_list_data = [task.as_dict() for task in task_list]
        logger.info(f"获取的测试任务列表为 ====> {task_list_data}")
        return {"code": 0, "msg": {"data": task_list_data}}

    def post(self):
        """
        1. 调用jenkins执行用例，获取测试报告， done
        2. 测试报告，测试用例执行情况写入数据库
        :return:
        """
        logger.info("task post method ")
        # 获取要执行的用例内容， [{"nodeid": "test_tag.py"}]
        # 当发送一个post请求， 格式为json格式的时候接受的数据信息
        case_datas = request.json
        logger.info(str(case_datas))
        case_data = [case_data["node_id"] for case_data in case_datas]
        # 调用jenkins执行用例，获取最终的报告路径
        # 先拿第一条数据去做执行，
        # 解决执行多个用例 python3 -m pytest
        # 讲用例内容拼接为 以下格式，就可以支持执行多条用例
        # 将这种格式["test_xx.py", "test_yy.py"]
        # 转换为test_yaml.py test_setup_teardown.py
        final_case_data = " ".join(case_data)
        logger.info(f"执行的用例内容为{final_case_data}")
        report_path = JenkinsUtils.invoke(final_case_data)
        logger.info(f"测试任务执行的报告为:{report_path}")
        ## 写入数据库
        task = Task(remark=final_case_data, report=report_path)
        db.session.add(task)
        db.session.commit()
        db.session.close()  # 关闭数据库连接
        return {"code": 0, "msg": "task success add"}
