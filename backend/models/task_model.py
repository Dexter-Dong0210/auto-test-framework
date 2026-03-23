"""
测试任务数据库管理
任务ID
用例信息
执行时间
执行报告
"""
from datetime import datetime

from backend.server import db


class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    remark = db.Column(db.String(120))  # 执行的用例信息
    # 用例的执行时间，通过default 参数 自动生成当前的时间信息
    created = db.Column(db.DateTime, nullable=False, default=datetime.now())
    report = db.Column(db.String(120))  # 测试报告的url

    def as_dict(self):
        return {
            "id": self.id,
            "remark": self.remark,
            "created": str(self.created),
            "report": self.report
        }


if __name__ == '__main__':
    # db.drop_all()
    db.create_all()
