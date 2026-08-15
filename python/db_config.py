import os

from dotenv import load_dotenv
from sqlalchemy import create_engine

# 加载项目根目录下的 .env
load_dotenv()

# 读取数据库配置
user = os.getenv("DB_USER")
password = os.getenv("DB_PASSWORD")
host = os.getenv("DB_HOST")
port = os.getenv("DB_PORT")
database = os.getenv("DB_NAME")

# 检查必要配置是否读取成功
if not all([user, password, host, port, database]):
    raise ValueError("数据库配置读取失败，请检查项目根目录下的 .env 文件")

# 创建 MySQL 数据库连接
engine = create_engine(
    f"mysql+pymysql://{user}:{password}@{host}:{port}/{database}"
)