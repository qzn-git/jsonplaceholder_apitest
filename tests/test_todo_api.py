import pytest
from api.todo_api import TodoAPI

class TestTodoAPI:
    """待办事项API测试"""
    
    @pytest.fixture(scope='class')
    def todo_api(self):
        """创建TodoAPI实例"""
        api = TodoAPI()
        yield api
        api.close()
    
    def test_get_todo_list(self, todo_api):
        """测试获取待办事项列表"""
        response = todo_api.get_todo_list()
        assert response.status_code == 200
        assert isinstance(response.json(), list)
        assert len(response.json()) > 0
    
    def test_get_todo_list_by_user(self, todo_api):
        """测试按用户ID获取待办事项"""
        response = todo_api.get_todo_list(user_id=1)
        assert response.status_code == 200
        assert isinstance(response.json(), list)
    
    def test_get_todo_list_completed(self, todo_api):
        """测试获取已完成的待办事项"""
        response = todo_api.get_todo_list(completed=True)
        assert response.status_code == 200
        assert isinstance(response.json(), list)
    
    def test_get_todo_detail(self, todo_api):
        """测试获取待办事项详情"""
        response = todo_api.get_todo_detail(1)
        assert response.status_code == 200
        assert 'id' in response.json()
        assert 'title' in response.json()
        assert 'completed' in response.json()
    
    def test_create_todo(self, todo_api):
        """测试创建待办事项"""
        todo_data = {
            'title': '测试待办事项',
            'completed': False,
            'userId': 1
        }
        response = todo_api.create_todo(todo_data)
        assert response.status_code == 201
        assert 'id' in response.json()
        assert response.json()['title'] == '测试待办事项'
    
    def test_update_todo(self, todo_api):
        """测试更新待办事项"""
        todo_data = {
            'title': '更新后的待办',
            'completed': True,
            'userId': 1
        }
        response = todo_api.update_todo(1, todo_data)
        assert response.status_code == 200
        assert response.json()['completed'] == True
    
    def test_delete_todo(self, todo_api):
        """测试删除待办事项"""
        response = todo_api.delete_todo(1)
        assert response.status_code == 200