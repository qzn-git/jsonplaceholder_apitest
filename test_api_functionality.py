from api.user_api import UserAPI
import json

print("开始测试API功能...")

# 创建API实例
api = UserAPI()
print("API实例创建成功")

# 测试获取用户列表
print("\n测试获取用户列表:")
try:
    response = api.get_user_list()
    print(f"状态码: {response.status_code}")
    print(f"响应内容: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
except Exception as e:
    print(f"测试失败: {str(e)}")

# 关闭API实例
api.close()
print("\n测试完成")
