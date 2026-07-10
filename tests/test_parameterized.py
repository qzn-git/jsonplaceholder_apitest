import pytest
from api.user_api import UserAPI
from api.todo_api import TodoAPI
from api.post_api import PostAPI

class TestParameterized:
    """参数化测试 - 用不同参数组合测试接口"""
    
    @pytest.fixture(scope='class')
    def apis(self):
        """创建API实例"""
        return {
            'user': UserAPI(),
            'todo': TodoAPI(),
            'post': PostAPI()
        }
    
    @pytest.mark.parametrize("user_id,expected_min_count", [
        (1, 1),
        (2, 1),
        (10, 1),
    ])
    def test_get_posts_by_user(self, apis, user_id, expected_min_count):
        """参数化测试：按不同用户ID获取帖子"""
        response = apis['post'].get_post_list(user_id=user_id)
        assert response.status_code == 200
        posts = response.json()
        assert isinstance(posts, list)
        assert len(posts) >= expected_min_count
        for post in posts:
            assert post['userId'] == user_id
    
    @pytest.mark.parametrize("completed,expected_type", [
        (True, bool),
        (False, bool),
    ])
    def test_get_todos_by_completed_status(self, apis, completed, expected_type):
        """参数化测试：按完成状态获取待办事项"""
        response = apis['todo'].get_todo_list(completed=completed)
        assert response.status_code == 200
        todos = response.json()
        assert isinstance(todos, list)
        for todo in todos:
            assert isinstance(todo['completed'], expected_type)
            assert todo['completed'] == completed
    
    @pytest.mark.parametrize("user_id", [1, 2, 3, 4, 5])
    def test_get_user_detail_multiple_users(self, apis, user_id):
        """参数化测试：获取多个用户详情"""
        response = apis['user'].get_user_detail(user_id)
        assert response.status_code == 200
        user = response.json()
        assert user['id'] == user_id
        assert 'name' in user
        assert 'email' in user
    
    @pytest.mark.parametrize("todo_id,title", [
        (1, "delectus aut autem"),
        (2, "quis ut nam facilis et officia qui"),
        (3, "fugiat veniam minus"),
    ])
    def test_todo_title_validation(self, apis, todo_id, title):
        """参数化测试：验证待办事项标题"""
        response = apis['todo'].get_todo_detail(todo_id)
        assert response.status_code == 200
        assert response.json()['title'] == title