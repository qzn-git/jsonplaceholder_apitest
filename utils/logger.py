import logging
import os
import time
from utils.config_manager import ConfigManager

class Logger:
    """日志管理类"""
    
    def __init__(self):
        self.config = ConfigManager()
        self.log_level = self.config.get_log_level()
        self.logger = self._setup_logger()
    
    def _setup_logger(self):
        """设置日志"""
        # 创建logger实例
        logger = logging.getLogger('api_test')
        logger.setLevel(getattr(logging, self.log_level))
        
        # 清除默认的 handlers
        logger.handlers = []
        
        # 创建日志目录
        log_dir = 'logs'
        if not os.path.exists(log_dir):
            os.makedirs(log_dir)
        
        # 创建文件handler
        log_file = os.path.join(log_dir, f'api_test_{time.strftime("%Y%m%d_%H%M%S")}.log')
        file_handler = logging.FileHandler(log_file, encoding='utf-8')
        file_handler.setLevel(getattr(logging, self.log_level))
        
        # 创建控制台handler
        console_handler = logging.StreamHandler()
        console_handler.setLevel(getattr(logging, self.log_level))
        
        # 设置日志格式
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        file_handler.setFormatter(formatter)
        console_handler.setFormatter(formatter)
        
        # 添加handlers
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)
        
        return logger
    
    def get_logger(self):
        """获取logger实例"""
        return self.logger

# 创建全局logger实例
logger_instance = Logger().get_logger()
