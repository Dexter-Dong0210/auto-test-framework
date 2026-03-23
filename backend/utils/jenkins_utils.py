"""
Jenkins操作的封装
"""

from jenkinsapi.jenkins import Jenkins


class JenkinsUtils:
    BASE_URL = "http://www.loseweight.ren:8080/"  # Jenkins服务地址
    USERNAME = "admin"  # Jenkins的用户ing
    PASSWORD = "11226b92e460058bb05efc971b9fae92f8"  # Jenkins用户的token
    JOB = "pythonck_19"

    @classmethod
    def get_version(cls):
        # 关联Jenkins服务
        # 获得Jenkins实例对象
        jenkins = Jenkins(cls.BASE_URL, cls.USERNAME, cls.PASSWORD)
        return jenkins.version

    @classmethod
    def invoke(cls, task):
        """
        构建job操作
        :param: task 传递要构建的用例名称
        :return:
        """
        jenkins = Jenkins(cls.BASE_URL, cls.USERNAME, cls.PASSWORD)
        # 拿到当前jenkins所有的job
        # 获取一个job的实例对象
        ck19_job = jenkins.get_job(cls.JOB)
        # 构建job, 通过build_params 传递jenkins参数信息，
        # {}key值代表，参数名，
        ck19_job.invoke(build_params={"task": task})
        # allure报告路径
        # http://www.loseweight.ren:8080/job/pythonck_19/7/allure/
        # http://www.loseweight.ren:8080/job/pythonck_19/6/allure/
        # 获取构建次数，拼接报告地址。
        # time.sleep(10)
        # 轮询方法
        first_build_number = ck19_job.get_last_buildnumber()
        # get_last_buildnumber获取的是完成的构建编号
        # 为了获取最新的构建编号，轮询状态信息
        while True:
            finished_build_number = ck19_job.get_last_buildnumber()
            # 当第一次获取的构建编号，和最终获取的构建编号不一致时
            # 就认为，finished_build_number是最新的构建号
            if first_build_number != finished_build_number:
                # 拼接报告数据
                # http://www.loseweight.ren:8080/job/pythonck_19/6/allure/
                report_path = cls.BASE_URL + "job/" + cls.JOB + "/" + \
                              str(finished_build_number) + "/allure/"
                return report_path
            # todo: 异常处理， 设定一个超时时间，或者超时次数
