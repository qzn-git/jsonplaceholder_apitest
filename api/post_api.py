from api.base_api import BaseAPI

class PostAPI(BaseAPI):
    """帖子相关API"""
    
    def get_post_list(self, user_id=None):
        """获取帖子列表"""
        url = '/posts'
        params = {}
        if user_id:
            params['userId'] = user_id
        return self.get(url, params=params)
    
    def get_post_detail(self, post_id):
        """获取帖子详情"""
        url = f'/posts/{post_id}'
        return self.get(url)
    
    def create_post(self, post_data):
        """创建帖子"""
        url = '/posts'
        return self.post(url, json=post_data)
    
    def update_post(self, post_id, post_data):
        """更新帖子"""
        url = f'/posts/{post_id}'
        return self.put(url, json=post_data)
    
    def delete_post(self, post_id):
        """删除帖子"""
        url = f'/posts/{post_id}'
        return self.delete(url)
    
    def get_post_comments(self, post_id):
        """获取帖子评论"""
        url = f'/posts/{post_id}/comments'
        return self.get(url)