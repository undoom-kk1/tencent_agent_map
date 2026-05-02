# 连接数据库
import os
from sqlmodel import SQLModel, create_engine, Session
from dotenv import load_dotenv

load_dotenv()

# SQLite 数据库文件路径
DB_PATH = os.getenv("DB_PATH", "data.db")

# 连接地址
DATABASE_URL = f"sqlite:///{DB_PATH}"

# 连接引擎
engine = create_engine(DATABASE_URL, echo=False)

# 会话工厂
def get_session():
    with Session(engine) as session:
        yield session

# 初始化数据库
def init_db():
    SQLModel.metadata.create_all(engine)