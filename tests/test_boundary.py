import pytest
from api.user_api import UserAPI
from api.post_api import PostAPI
from api.todo_api import TodoAPI

class TestBoundaryConditions:
    """边界条件测试 - 测试极端情况和异常输入"""
    
    @pytest.fixture(scope='class')
    def apis(self):
        """创建API实例"""
        return {
            'user': UserAPI(),
            'post': PostAPI(),
            'todo': TodoAPI()
        }
    
    def test_get_nonexistent_user(self, apis):
        """测试获取不存在的用户"""
        response = apis['user'].get_user_detail(9999)
        assert response.status_code == 404
    
    def test_get_nonexistent_post(self, apis):
        """测试获取不存在的帖子"""
        response = apis['post'].get_post_detail(9999)
        assert response.status_code == 404
    
    def test_get_nonexistent_todo(self, apis):
        """测试获取不存在的待办事项"""
        response = apis['todo'].get_todo_detail(9999)
        assert response.status_code == 404
    
    def test_create_user_empty_data(self, apis):
        """测试创建用户时传入空数据"""
        response = apis['user'].create_user({})
        assert response.status_code == 201
        assert 'id' in response.json()
    
    def test_create_post_empty_title(self, apis):
        """测试创建帖子时标题为空"""
        post_data = {
            'title': '',
            'body': '有内容但标题为空',
            'userId': 1
        }
        response = apis['post'].create_post(post_data)
        assert response.status_code == 201
        assert response.json()['title'] == ''
    
    def test_create_todo_none_completed(self, apis):
        """测试创建待办事项时completed字段为None"""
        todo_data = {
            'title': '测试待办',
            'completed': None,
            'userId': 1
        }
        response = apis['todo'].create_todo(todo_data)
        assert response.status_code == 201
    
    def test_update_with_empty_body(self, apis):
        """测试更新帖子时内容为空"""
        update_data = {
            'title': '新标题',
            'body': '',
            'userId': 1
        }
        response = apis['post'].update_post(1, update_data)
        assert response.status_code == 200
        assert response.json()['body'] == ''
    
    def test_delete_nonexistent_resource(self, apis):
        """测试删除不存在的资源"""
        response = apis['user'].delete_user(9999)
        assert response.status_code == 200
    
    def test_get_post_comments_nonexistent(self, apis):
        """测试获取不存在帖子的评论"""
        response = apis['post'].get_post_comments(9999)
        assert response.status_code == 200
        assert response.json() == []
    
    def test_create_post_with_large_title(self, apis):
        """测试创建帖子时标题过长"""
        long_title = 'a' * 1000
        post_data = {
            'title': long_title,
            'body': '正常内容',
            'userId': 1
        }
        response = apis['post'].create_post(post_data)
        assert response.status_code == 201
        assert response.json()['title'] == long_title