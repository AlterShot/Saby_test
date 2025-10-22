import os
import logging
from datetime import datetime

def get_logger():
    logger = logging.getLogger("logger_saby_test")
    if not logger.hasHandlers():
        logger.setLevel(logging.INFO)
        if not os.path.exists('logs'):
            os.makedirs('logs')

        logger_file = f'logs/test_log_{datetime.now().strftime("%Y-%m-%d_%H-%M-%S")}.log'

        file_handler = logging.FileHandler(logger_file, encoding="utf-8")
        formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger