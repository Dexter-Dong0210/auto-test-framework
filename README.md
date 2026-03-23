# 自动化测试平台 (Automation Test Demo)

> 作者：Dexter-Dong191
> 
> 一个综合性的自动化测试学习与演示项目，涵盖接口测试、Web UI测试、移动端App测试等多个领域。

---

## 📋 项目简介

本项目是一个完整的自动化测试解决方案，包含：
- **后端服务**：Flask RESTful API + MySQL 数据库
- **前端界面**：Vue.js 2.x + Vuetify 可视化测试管理平台
- **接口自动化**：Pytest + Allure 报告
- **Web UI自动化**：Selenium + Page Object 模式
- **移动端自动化**：Appium + PO 模式
- **Mock技术**：mitmproxy 接口拦截与改写

---

## 🏗️ 项目结构

```
automation-test-demo/
├── backend/              # Flask 后端服务
│   ├── server.py         # 主服务入口
│   ├── apis/             # RESTful API 接口
│   ├── models/           # SQLAlchemy 数据模型
│   ├── demo/             # Flask 学习示例
│   └── utils/            # 工具类
├── test_fronted/         # Vue.js 前端项目
│   ├── src/
│   │   ├── views/        # 页面组件
│   │   ├── api/          # API 接口封装
│   │   └── router/       # 路由配置
│   └── package.json
├── testing/              # Pytest 单元测试练习
│   ├── test_*.py         # 各类测试示例
│   ├── conftest.py       # Pytest 配置
│   └── pytest.ini
├── test_selenium/        # Web UI 自动化测试
│   ├── po/               # Page Object 层
│   └── tests/            # 测试用例层
├── test_appium/          # 移动端自动化测试
│   ├── testpo1~4/        # PO 模式演进版本
│   └── test_*.py
├── test_pytest/          # API 自动化测试框架
│   ├── api/              # 接口封装层
│   └── tests/            # 测试用例层
├── test_pytesthook/      # Pytest 钩子函数学习
├── mock_study/           # Mock 技术学习
└── pythoncode/           # 被测代码示例
    └── calculator.py     # 计算器类
```

---

## 🚀 快速开始

### 1. 环境要求

- Python 3.8+
- Node.js 16+
- MySQL 5.7+
- Chrome 浏览器 (Web UI 测试)
- Android 模拟器/真机 (Appium 测试)

### 2. 后端服务启动

```bash
# 安装 Python 依赖
pip install flask flask-cors flask-sqlalchemy flask-restful pymysql

# 启动后端服务
cd backend
python server.py
```

后端服务默认运行在 `http://127.0.0.1:5000`

### 3. 前端项目启动

```bash
cd test_fronted

# 安装依赖
npm install --legacy-peer-deps

# 启动开发服务器
npm run serve
```

前端服务默认运行在 `http://localhost:8080`

### 4. 运行测试

```bash
# 运行 Pytest 测试
cd testing
pytest

# 运行 Selenium 测试
cd test_selenium
pytest

# 运行 Appium 测试
cd test_appium
pytest
```

---

## 📚 各模块说明

### 🔷 Backend - 测试平台后端

| 接口 | 功能 |
|------|------|
| `/testcase` | 测试用例的 CRUD 操作 |
| `/task` | 测试任务的创建与执行 |

**核心功能**：
- 测试用例管理（增删改查）
- 测试任务执行（集成 Jenkins）
- 测试报告存储

### 🔷 Test_Fronted - 前端管理界面

**技术栈**：Vue 2.x + Vuetify + Vue Router + Axios

**页面**：
- 首页 (Home)
- 测试用例管理 (Testcase)
- 测试任务管理 (Task)

### 🔷 Testing - Pytest 学习

涵盖 Pytest 框架的各种特性：
- Fixture 机制
- 参数化测试
- Allure 报告集成
- YAML 数据驱动
- 并发测试 (pytest-xdist)

### 🔷 Test_Selenium - Web UI 自动化

**设计模式**：Page Object (PO)

**结构**：
- `po/` - 页面对象层
- `tests/` - 测试用例层

### 🔷 Test_Appium - 移动端自动化

包含 4 个版本的 PO 模式演进：
- `testpo1/` - 基础版
- `testpo2/` - 加入 BasePage
- `testpo3/` - 优化版
- `testpo4/` - 完整版

### 🔷 Test_Pytest - API 自动化框架

**三层架构**：
- `base_api.py` - 基础 HTTP 请求封装
- `tag.py` - 业务 API 封装
- `test_tag.py` - 测试用例

### 🔷 Mock_Study - 接口 Mock

**工具**：mitmproxy

- 请求/响应拦截
- 本地数据映射
- 接口改写

---

## ⚙️ 配置说明

### 后端数据库配置

编辑 `backend/server.py`：

```python
username = "root"
pwd = "your_password"
ip = "127.0.0.1"
port = 3306
database = "ck19"
```

### Pytest 配置

编辑 `testing/pytest.ini`：

```ini
[pytest]
markers = add
          div
addopts = --capture=no --alluredir ./result
```

---

## 📊 测试报告

项目集成 Allure 测试报告：

```bash
# 运行测试并生成报告
pytest --alluredir ./result

# 查看报告
allure serve ./result
```

---

## 🛠️ 技术栈

| 类别 | 技术 |
|------|------|
| 后端 | Flask, Flask-RESTful, SQLAlchemy, MySQL |
| 前端 | Vue.js, Vuetify, Axios |
| 测试框架 | Pytest, Allure |
| Web UI | Selenium WebDriver |
| 移动端 | Appium |
| Mock | mitmproxy |
| CI/CD | Jenkins |

---

## 📝 注意事项

1. **数据库**：启动后端前确保 MySQL 服务已运行
2. **前端依赖**：使用 `--legacy-peer-deps` 安装以兼容旧版 Vue CLI
3. **Appium**：需要配置 Android SDK 和模拟器/真机
4. **Selenium**：需要安装对应版本的 ChromeDriver

---

## 📄 License

MIT License

---

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

---

**Author**: Dexter-Dong191  
**Email**: [your-email@example.com]  
**GitHub**: [https://github.com/Dexter-Dong191]
