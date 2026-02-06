"""
Logging Configuration Module

Provides centralized logging configuration for the Flask application.
"""

import logging
import logging.handlers
import os
from datetime import datetime


class LoggerSetup:
    """Configure logging for the application"""
    
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    LOG_DIR = 'logs'
    LOG_FORMAT = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    
    @classmethod
    def setup_logger(cls, name: str, level: str = None) -> logging.Logger:
        """
        Setup a logger with both file and console handlers
        
        Args:
            name: Logger name (usually __name__)
            level: Log level (default: INFO)
        
        Returns:
            Configured logger instance
        """
        if level is None:
            level = cls.LOG_LEVEL
        
        logger = logging.getLogger(name)
        logger.setLevel(getattr(logging, level))
        
        # Create logs directory if it doesn't exist
        if not os.path.exists(cls.LOG_DIR):
            os.makedirs(cls.LOG_DIR)
        
        # Console handler
        console_handler = logging.StreamHandler()
        console_handler.setLevel(getattr(logging, level))
        console_formatter = logging.Formatter(cls.LOG_FORMAT)
        console_handler.setFormatter(console_formatter)
        
        # File handler with rotation
        log_file = os.path.join(
            cls.LOG_DIR,
            f'{name.replace(".", "_")}_{datetime.now().strftime("%Y%m%d")}.log'
        )
        file_handler = logging.handlers.RotatingFileHandler(
            log_file,
            maxBytes=10485760,  # 10MB
            backupCount=5
        )
        file_handler.setLevel(getattr(logging, level))
        file_formatter = logging.Formatter(cls.LOG_FORMAT)
        file_handler.setFormatter(file_formatter)
        
        # Add handlers to logger
        if not logger.handlers:  # Avoid duplicate handlers
            logger.addHandler(console_handler)
            logger.addHandler(file_handler)
        
        return logger
    
    @classmethod
    def setup_app_logging(cls, app):
        """
        Setup logging for Flask application
        
        Args:
            app: Flask application instance
        """
        # Remove default Flask logger handlers
        if not app.debug and not app.testing:
            for handler in app.logger.handlers:
                app.logger.removeHandler(handler)
            
            # Add custom handlers
            logger = cls.setup_logger(app.name)
            app.logger = logger
        
        return app


def get_logger(name: str) -> logging.Logger:
    """
    Convenience function to get a configured logger
    
    Args:
        name: Logger name
    
    Returns:
        Configured logger instance
    """
    return LoggerSetup.setup_logger(name)


if __name__ == '__main__':
    # Example usage
    logger = get_logger('test_app')
    
    logger.debug('This is a debug message')
    logger.info('This is an info message')
    logger.warning('This is a warning message')
    logger.error('This is an error message')
    logger.critical('This is a critical message')
    
    print("Logging setup complete. Check the 'logs' directory for log files.")
