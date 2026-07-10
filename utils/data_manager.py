import yaml
import os

class DataManager:
    """测试数据管理类"""
    
    def __init__(self, data_file='data/test_data.yaml'):
        self.data_file = data_file
        self.data = self._load_data()
    
    def _load_data(self):
        """加载测试数据"""
        with open(self.data_file, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f)
    
    def get_data(self, key, default=None):
        """获取指定键的测试数据"""
        # 支持通过点号分隔的路径获取数据
        keys = key.split('.')
        result = self.data
        
        for k in keys:
            if isinstance(result, dict) and k in result:
                result = result[k]
            else:
                return default
        
        return result
    
    def get_user_data(self, key, default=None):
        """获取用户相关测试数据"""
        return self.get_data(f'user_data.{key}', default)
