import yaml
import os

class ConfigManager:
    """配置管理类"""
    
    def __init__(self, config_file='config/config.yaml'):
        self.config_file = config_file
        self.config = self._load_config()
    
    def _load_config(self):
        """加载配置文件"""
        with open(self.config_file, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f)
    
    def get_env_config(self, env='dev'):
        """获取指定环境的配置"""
        return self.config.get('environments', {}).get(env, {})
    
    def get_base_url(self, env='dev'):
        """获取基础URL"""
        return self.get_env_config(env).get('base_url')
    
    def get_timeout(self, env='dev'):
        """获取超时时间"""
        return self.get_env_config(env).get('timeout', 30)
    
    def get_test_config(self):
        """获取测试配置"""
        return self.config.get('test', {})
    
    def get_retry_count(self):
        """获取重试次数"""
        return self.get_test_config().get('retry_count', 3)
    
    def get_retry_interval(self):
        """获取重试间隔"""
        return self.get_test_config().get('retry_interval', 2)
    
    def get_log_level(self):
        """获取日志级别"""
        return self.get_test_config().get('log_level', 'INFO')
