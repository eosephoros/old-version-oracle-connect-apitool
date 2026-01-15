import os
from dotenv import load_dotenv

# 加载.env文件中的环境变量
load_dotenv()

# Oracle数据库配置
ORACLE_DB_CONFIG = {
    'host': os.getenv('ORACLE_HOST', 'localhost'),
    'port': os.getenv('ORACLE_PORT', '1521'),
    'service_name': os.getenv('ORACLE_SERVICE_NAME', 'XE'),
    'username': os.getenv('ORACLE_USERNAME', 'system'),
    'password': os.getenv('ORACLE_PASSWORD', 'oracle'),
}