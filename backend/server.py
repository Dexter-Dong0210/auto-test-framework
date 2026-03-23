from flask import Flask, request
from flask_cors import CORS
from flask_restful import Resource, Api
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
api = Api(app)
# 解决跨域问题
CORS(app, supports_credentials=True)

# get请求
# @app.route("/testcase", methods=["get"])
# def select_case():
#     logger.info("get method ")
#     return {"code": 0, "msg": "get success"}
#
#
# @app.route("/testcase", methods=["post"])
# def post_case():
#     return {"code": 0, "msg": "post success"}
#
#
# @app.route("/testcase", methods=["delete"])
# def delete_case():
#     return {"code": 0, "msg": "delete success"}
#
#
# @app.route("/testcase", methods=["put"])
# def put_case():
#     return {"code": 0, "msg": "put success"}
#
#
# @app.route("/testcase", methods=["get", "put", "post", "delete"])
# def test_case():
#     if request.method == "GET":
#         pass
#     elif request.method == "put":
#         pass
username = "root"
pwd = "1qaz9ol."
ip = "134.175.28.202"
port = 3306
database = "ck19"
app.config['SQLALCHEMY_DATABASE_URI'] = \
    f'mysql+pymysql://{username}:{pwd}@{ip}:{port}/{database}?charset=utf8'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = True
db = SQLAlchemy(app)


def router():
    from backend.apis.task_api import TaskServer
    from backend.apis.testcase_api import TestCaseServer
    api.add_resource(TestCaseServer, '/testcase')
    api.add_resource(TaskServer, '/task')


if __name__ == '__main__':
    # db.create_all()
    # 调用路由管理函数，注册接口到flask
    router()
    app.run(debug=True)
