
from flask import Flask
# 导入数据
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import create_engine
# 导入配置文件
from config import Config

db_engine = create_engine(Config.SQLALCHEMY_DATABASE_URI)

#初始化一个Flask对象
#Flask()
#需要传递一个参数   __name__

application = Flask(__name__)
# 添加配置信息
application.config.from_object(Config)
# 初始化app应用实例
# 建立数据库关系
db = SQLAlchemy(application)
#添加路由
from app import routes,models

# 注释掉自动创建表，因为数据库已经存在表结构
# with application.app_context():
#     db.create_all()
