from api.user_api import UserAPI
from utils.data_manager import DataManager

# 创建API实例
api = UserAPI()
data_manager = DataManager()

print("开始测试API功能...")

# 测试获取用户列表
print("\n1. 测试获取用户列表:")
try:
    response = api.get_user_list()
    print(f"状态码: {response.status_code}")
    print(f"响应内容: {response.text}")
except Exception as e:
    print(f"测试失败: {str(e)}")

# 测试创建用户
print("\n2. 测试创建用户:")
try:
    user_data = data_manager.get_user_data('create_user.valid')
    response = api.create_user(user_data)
    print(f"状态码: {response.status_code}")
    print(f"响应内容: {response.text}")
except Exception as e:
    print(f"测试失败: {str(e)}")

# 关闭API实例
api.close()
print("\n测试完成")
