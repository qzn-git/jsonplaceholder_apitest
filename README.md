# 接口自动化测试框架

## 项目简介

这是一个基于 Python 的 REST API 自动化测试框架，支持多种测试类型，包括单接口测试、集成测试、参数化测试和边界条件测试。

## 项目结构

```
Apitest/
├── api/                     # API接口模块
│   ├── base_api.py          # API请求基类
│   ├── user_api.py          # 用户相关API
│   ├── post_api.py          # 帖子相关API
│   └── todo_api.py          # 待办事项API
├── config/                  # 配置文件
│   └── config.yaml          # 测试环境配置
├── data/                    # 测试数据
│   └── test_data.yaml       # 测试数据文件
├── logs/                    # 日志文件（自动生成）
├── reports/                 # 测试报告（自动生成）
├── tests/                   # 测试用例
│   ├── test_user_api.py     # 用户API测试
│   ├── test_post_api.py     # 帖子API测试
│   ├── test_todo_api.py     # 待办事项API测试
│   ├── test_integration.py  # 集成测试
│   ├── test_parameterized.py# 参数化测试
│   └── test_boundary.py     # 边界条件测试
├── utils/                   # 工具类
│   ├── config_manager.py    # 配置管理
│   ├── data_manager.py      # 测试数据管理
│   └── logger.py            # 日志管理
├── pytest.ini               # pytest配置文件
├── requirements.txt         # 依赖包文件
└── README.md                # 项目说明文档
```

## 环境要求

- Python 3.7+
- pip

## 安装依赖

```bash
pip install -r requirements.txt
```

## 运行测试

### 运行所有测试

```bash
pytest
```

### 运行指定测试文件

```bash
pytest tests/test_user_api.py
```

### 运行指定测试用例

```bash
pytest tests/test_user_api.py::TestUserAPI::test_get_user_list
```

### 生成测试报告

测试报告将自动生成在 `reports/report.html` 文件中。

## 测试类型说明

### 1. 单接口测试
- 测试单个 API 端点的功能
- 文件：`test_user_api.py`, `test_post_api.py`, `test_todo_api.py`

### 2. 集成测试
- 测试多个接口之间的协作流程
- 文件：`test_integration.py`

### 3. 参数化测试
- 使用不同参数组合测试同一接口
- 文件：`test_parameterized.py`

### 4. 边界条件测试
- 测试极端情况和异常输入
- 文件：`test_boundary.py`

## 配置说明

### 环境配置

在 `config/config.yaml` 文件中配置测试环境：

```yaml
environments:
  dev:
    base_url: "https://jsonplaceholder.typicode.com"
    timeout: 30
  test:
    base_url: "https://jsonplaceholder.typicode.com"
    timeout: 30
  prod:
    base_url: "https://jsonplaceholder.typicode.com"
    timeout: 30
```

### 测试配置

```yaml
test:
  retry_count: 3        # 重试次数
  retry_interval: 2     # 重试间隔（秒）
  log_level: "INFO"     # 日志级别
```

## 扩展指南

### 添加新的API接口

1. 在 `api/` 目录下创建新的API模块文件
2. 继承 `BaseAPI` 类，实现具体的API方法

### 添加新的测试用例

1. 在 `tests/` 目录下创建新的测试文件
2. 编写测试用例，使用 pytest 框架

### 添加测试数据

在 `data/test_data.yaml` 文件中添加新的测试数据

## 日志管理

日志文件将生成在 `logs/` 目录下，按日期分割。

## 测试覆盖统计

| 测试类型 | 文件 | 测试用例数 |
|----------|------|-----------|
| 用户API | test_user_api.py | 6 |
| 帖子API | test_post_api.py | 8 |
| 待办API | test_todo_api.py | 7 |
| 集成测试 | test_integration.py | 3 |
| 参数化测试 | test_parameterized.py | 12 |
| 边界条件 | test_boundary.py | 10 |
| **总计** | | **47** |