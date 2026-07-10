from api.base_api import BaseAPI

class TodoAPI(BaseAPI):
    """待办事项API"""
    
    def get_todo_list(self, user_id=None, completed=None):
        """获取待办事项列表"""
        url = '/todos'
        params = {}
        if user_id:
            params['userId'] = user_id
        if completed is not None:
            params['completed'] = completed
        return self.get(url, params=params)
    
    def get_todo_detail(self, todo_id):
        """获取待办事项详情"""
        url = f'/todos/{todo_id}'
        return self.get(url)
    
    def create_todo(self, todo_data):
        """创建待办事项"""
        url = '/todos'
        return self.post(url, json=todo_data)
    
    def update_todo(self, todo_id, todo_data):
        """更新待办事项"""
        url = f'/todos/{todo_id}'
        return self.put(url, json=todo_data)
    
    def delete_todo(self, todo_id):
        """删除待办事项"""
        url = f'/todos/{todo_id}'
        return self.delete(url)