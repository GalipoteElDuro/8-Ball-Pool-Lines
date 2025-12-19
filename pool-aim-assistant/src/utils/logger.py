import logging
import sys
from pathlib import Path
from datetime import datetime

class Logger:
    """Sistema de logging configurado"""
    
    def __init__(self, name: str, config: dict):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(getattr(logging, config.get('debug.log_level', 'INFO')))
        
        # Limpiar handlers existentes
        self.logger.handlers.clear()
        
        # Formato
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        
        # Console handler
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setFormatter(formatter)
        self.logger.addHandler(console_handler)
        
        # File handler
        if config.get('debug.log_to_file', True):
            log_dir = Path('logs')
            log_dir.mkdir(exist_ok=True)
            
            log_file = log_dir / f"pool_assistant_{datetime.now().strftime('%Y%m%d')}.log"
            file_handler = logging.FileHandler(log_file)
            file_handler.setFormatter(formatter)
            self.logger.addHandler(file_handler)
    
    def debug(self, msg: str):
        self.logger.debug(msg)
    
    def info(self, msg: str):
        self.logger.info(msg)
    
    def warning(self, msg: str):
        self.logger.warning(msg)
    
    def error(self, msg: str):
        self.logger.error(msg)