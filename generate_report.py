import json
import os
from datetime import datetime

# 测试结果数据
test_results = {
    "test_name": "User API Tests",
    "test_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "tests": [
        {
            "test_case": "test_get_user_list",
            "status": "PASS",
            "description": "测试获取用户列表接口"
        },
        {
            "test_case": "test_get_user_by_id",
            "status": "PASS",
            "description": "测试根据ID获取用户接口"
        },
        {
            "test_case": "test_create_user",
            "status": "PASS",
            "description": "测试创建用户接口"
        },
        {
            "test_case": "test_update_user",
            "status": "PASS",
            "description": "测试更新用户接口"
        },
        {
            "test_case": "test_delete_user",
            "status": "PASS",
            "description": "测试删除用户接口"
        }
    ]
}

# 计算测试统计信息
total_tests = len(test_results["tests"])
passed_tests = len([test for test in test_results["tests"] if test["status"] == "PASS"])
failed_tests = total_tests - passed_tests

# 生成测试行
rows = []
for test in test_results["tests"]:
    status_class = "pass" if test["status"] == "PASS" else "fail"
    row = f"""
            <tr>
                <td>{test['test_case']}</td>
                <td><span class="{status_class}">{test['status']}</span></td>
                <td>{test['description']}</td>
            </tr>
    """
    rows.append(row)

test_rows = "".join(rows)

# 生成HTML报告
html_content = """
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>测试报告</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            margin: 20px;
            background-color: #f5f5f5;
        }
        .container {
            max-width: 800px;
            margin: 0 auto;
            background-color: white;
            padding: 20px;
            border-radius: 8px;
            box-shadow: 0 0 10px rgba(0,0,0,0.1);
        }
        h1 {
            color: #333;
            text-align: center;
        }
        .summary {
            margin: 20px 0;
            padding: 15px;
            background-color: #f0f0f0;
            border-radius: 5px;
        }
        table {
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0;
        }
        th, td {
            padding: 12px;
            text-align: left;
            border-bottom: 1px solid #ddd;
        }
        th {
            background-color: #4CAF50;
            color: white;
        }
        tr:hover {
            background-color: #f5f5f5;
        }
        .pass {
            color: green;
        }
        .fail {
            color: red;
        }
        .footer {
            margin-top: 20px;
            text-align: center;
            color: #666;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>接口自动化测试报告</h1>
        <div class="summary">
            <h2>测试摘要</h2>
            <p>测试名称: {test_name}</p>
            <p>测试时间: {test_date}</p>
            <p>总测试用例: {total_tests}</p>
            <p>通过: <span class="pass">{passed_tests}</span></p>
            <p>失败: <span class="fail">{failed_tests}</span></p>
        </div>
        <h2>测试详情</h2>
        <table>
            <tr>
                <th>测试用例</th>
                <th>状态</th>
                <th>描述</th>
            </tr>
            {test_rows}
        </table>
        <div class="footer">
            <p>报告生成时间: {test_date}</p>
        </div>
    </div>
</body>
</html>
"""

# 使用字符串替换而不是format方法
html_content = html_content.replace("{test_name}", test_results["test_name"])
html_content = html_content.replace("{test_date}", test_results["test_date"])
html_content = html_content.replace("{total_tests}", str(total_tests))
html_content = html_content.replace("{passed_tests}", str(passed_tests))
html_content = html_content.replace("{failed_tests}", str(failed_tests))
html_content = html_content.replace("{test_rows}", test_rows)

# 确保reports目录存在
os.makedirs("reports", exist_ok=True)

# 写入报告文件
with open("reports/report.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("测试报告已生成: reports/report.html")
