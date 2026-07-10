import pytest
from api.user_api import UserAPI
from utils.data_manager import DataManager

class TestUserAPI:
    """用户API测试"""
    
    @pytest.fixture(scope='class')
    def user_api(self):
        """创建UserAPI实例"""
        api = UserAPI()
        yield api
        api.close()
    
    @pytest.fixture(scope='class')
    def data_manager(self):
        """创建DataManager实例"""
        return DataManager()
    
    def test_get_user_list(self, user_api):
        """测试获取用户列表"""
        response = user_api.get_user_list()
        assert response.status_code == 200
        assert isinstance(response.json(), list)
    
    def test_create_user(self, user_api, data_manager):
        """测试创建用户"""
        user_data = data_manager.get_user_data('create_user.valid')
        response = user_api.create_user(user_data)
        assert response.status_code == 201
        assert 'id' in response.json()
    
    def test_create_user_invalid(self, user_api, data_manager):
        """测试创建无效用户 (JSONPlaceholder不验证数据，返回201)"""
        user_data = data_manager.get_user_data('create_user.invalid')
        response = user_api.create_user(user_data)
        assert response.status_code == 201
    
    def test_get_user_detail(self, user_api):
        """测试获取用户详情"""
        # 假设存在ID为1的用户
        response = user_api.get_user_detail(1)
        assert response.status_code == 200
        assert 'id' in response.json()
    
    def test_update_user(self, user_api, data_manager):
        """测试更新用户"""
        # 假设存在ID为1的用户
        user_data = data_manager.get_user_data('update_user.valid')
        response = user_api.update_user(1, user_data)
        assert response.status_code == 200
    
    def test_delete_user(self, user_api):
        """测试删除用户 (JSONPlaceholder返回200)"""
        # 假设存在ID为1的用户
        response = user_api.delete_user(1)
        assert response.status_code == 200