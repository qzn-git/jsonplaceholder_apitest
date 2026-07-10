import pytest
from api.post_api import PostAPI

class TestPostAPI:
    """帖子API测试"""
    
    @pytest.fixture(scope='class')
    def post_api(self):
        """创建PostAPI实例"""
        api = PostAPI()
        yield api
        api.close()
    
    def test_get_post_list(self, post_api):
        """测试获取帖子列表"""
        response = post_api.get_post_list()
        assert response.status_code == 200
        assert isinstance(response.json(), list)
        assert len(response.json()) > 0
    
    def test_get_post_list_by_user(self, post_api):
        """测试按用户ID获取帖子列表"""
        response = post_api.get_post_list(user_id=1)
        assert response.status_code == 200
        assert isinstance(response.json(), list)
    
    def test_get_post_detail(self, post_api):
        """测试获取帖子详情"""
        response = post_api.get_post_detail(1)
        assert response.status_code == 200
        assert 'id' in response.json()
        assert response.json()['id'] == 1
    
    def test_get_post_detail_not_found(self, post_api):
        """测试获取不存在的帖子"""
        response = post_api.get_post_detail(999)
        assert response.status_code == 404
    
    def test_create_post(self, post_api):
        """测试创建帖子"""
        post_data = {
            'title': '测试帖子标题',
            'body': '测试帖子内容',
            'userId': 1
        }
        response = post_api.create_post(post_data)
        assert response.status_code == 201
        assert 'id' in response.json()
        assert response.json()['title'] == '测试帖子标题'
    
    def test_update_post(self, post_api):
        """测试更新帖子"""
        post_data = {
            'title': '更新后的标题',
            'body': '更新后的内容',
            'userId': 1
        }
        response = post_api.update_post(1, post_data)
        assert response.status_code == 200
        assert response.json()['title'] == '更新后的标题'
    
    def test_delete_post(self, post_api):
        """测试删除帖子"""
        response = post_api.delete_post(1)
        assert response.status_code == 200
    
    def test_get_post_comments(self, post_api):
        """测试获取帖子评论"""
        response = post_api.get_post_comments(1)
        assert response.status_code == 200
        assert isinstance(response.json(), list)