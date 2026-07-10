import requests
from utils.logger import logger_instance as logger
from utils.config_manager import ConfigManager

class BaseAPI:
    """API请求基类"""
    
    def __init__(self, env='dev'):
        self.config = ConfigManager()
        self.base_url = self.config.get_base_url(env)
        self.timeout = self.config.get_timeout(env)
        self.session = requests.Session()
    
    def _request(self, method, url, **kwargs):
        """发送请求的核心方法"""
        # 构建完整的URL
        full_url = self.base_url + url if url.startswith('/') else self.base_url + '/' + url
        
        # 记录请求信息
        logger.info(f"发送{method}请求到: {full_url}")
        logger.info(f"请求参数: {kwargs}")
        
        try:
            # 发送请求
            response = self.session.request(
                method=method,
                url=full_url,
                timeout=self.timeout,
                **kwargs
            )
            
            # 记录响应信息
            logger.info(f"响应状态码: {response.status_code}")
            logger.info(f"响应内容: {response.text}")
            
            return response
        except Exception as e:
            logger.error(f"请求失败: {str(e)}")
            raise
    
    def get(self, url, params=None, **kwargs):
        """发送GET请求"""
        return self._request('GET', url, params=params, **kwargs)
    
    def post(self, url, data=None, json=None, **kwargs):
        """发送POST请求"""
        return self._request('POST', url, data=data, json=json, **kwargs)
    
    def put(self, url, data=None, json=None, **kwargs):
        """发送PUT请求"""
        return self._request('PUT', url, data=data, json=json, **kwargs)
    
    def delete(self, url, **kwargs):
        """发送DELETE请求"""
        return self._request('DELETE', url, **kwargs)
    
    def close(self):
        """关闭会话"""
        self.session.close()
