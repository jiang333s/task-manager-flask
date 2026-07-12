import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config(object):
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:root@localhost:3306/task_db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    # session加密的密钥,s=随机的24位数
    SECRET_KEY = os.urandom(24)

    # 每页数据数量
    PAGE_SIZE = 5
