import pytest
from api.user_api import UserAPI
from api.post_api import PostAPI
from api.todo_api import TodoAPI

class TestIntegration:
    """集成测试 - 测试多个接口协作"""
    
    @pytest.fixture(scope='class')
    def apis(self):
        """创建所有API实例"""
        user_api = UserAPI()
        post_api = PostAPI()
        todo_api = TodoAPI()
        yield {
            'user': user_api,
            'post': post_api,
            'todo': todo_api
        }
        user_api.close()
        post_api.close()
        todo_api.close()
    
    def test_user_post_flow(self, apis):
        """用户帖子流程：获取现有用户 → 获取其帖子 → 验证帖子属于该用户"""
        user_response = apis['user'].get_user_detail(1)
        assert user_response.status_code == 200
        user_id = user_response.json()['id']
        user_name = user_response.json()['name']
        
        posts_response = apis['post'].get_post_list(user_id=user_id)
        assert posts_response.status_code == 200
        posts = posts_response.json()
        assert isinstance(posts, list)
        assert len(posts) > 0
        
        first_post = posts[0]
        assert first_post['userId'] == user_id
        
        post_detail = apis['post'].get_post_detail(first_post['id'])
        assert post_detail.status_code == 200
        assert post_detail.json()['id'] == first_post['id']
    
    def test_user_todo_flow(self, apis):
        """用户待办流程：获取现有用户 → 获取其待办 → 验证待办关联"""
        user_response = apis['user'].get_user_detail(1)
        assert user_response.status_code == 200
        user_id = user_response.json()['id']
        
        todo_data = {
            'title': '集成测试待办',
            'completed': False,
            'userId': user_id
        }
        create_response = apis['todo'].create_todo(todo_data)
        assert create_response.status_code == 201
        assert create_response.json()['userId'] == user_id
        assert create_response.json()['title'] == '集成测试待办'
        
        existing_todos = apis['todo'].get_todo_list(user_id=user_id)
        assert existing_todos.status_code == 200
        assert isinstance(existing_todos.json(), list)
    
    def test_post_comment_flow(self, apis):
        """帖子评论流程：获取帖子 → 获取评论 → 验证评论属于该帖子"""
        post_id = 1
        post_response = apis['post'].get_post_detail(post_id)
        assert post_response.status_code == 200
        
        comments_response = apis['post'].get_post_comments(post_id)
        assert comments_response.status_code == 200
        comments = comments_response.json()
        assert isinstance(comments, list)
        assert len(comments) > 0
        
        for comment in comments:
            assert comment['postId'] == post_id