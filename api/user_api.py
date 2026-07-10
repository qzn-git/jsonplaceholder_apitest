from api.base_api import BaseAPI

class UserAPI(BaseAPI):
    """用户相关API"""
    
    def get_user_list(self, page=1, page_size=10):
        """获取用户列表"""
        url = '/users'
        params = {
            'page': page,
            'page_size': page_size
        }
        return self.get(url, params=params)
    
    def get_user_detail(self, user_id):
        """获取用户详情"""
        url = f'/users/{user_id}'
        return self.get(url)
    
    def create_user(self, user_data):
        """创建用户"""
        url = '/users'
        return self.post(url, json=user_data)
    
    def update_user(self, user_id, user_data):
        """更新用户"""
        url = f'/users/{user_id}'
        return self.put(url, json=user_data)
    
    def delete_user(self, user_id):
        """删除用户"""
        url = f'/users/{user_id}'
        return self.delete(url)
