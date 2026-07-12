from datetime import datetime
from flask import current_app
from itsdangerous import URLSafeTimedSerializer as Serializer

from app import db


# 用户数据库模型
class User(db.Model):
    __tablename__ = 'user'
    id = db.Column(db.BigInteger, primary_key=True, autoincrement=True)
    username = db.Column(db.String(100), index=True, unique=True)  # 修正为String(100)
    password = db.Column(db.String(100))  # 修正为String(100)
    create_time = db.Column(db.DateTime, default=datetime.utcnow)  # 修正为DateTime
    update_time = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)  # 修正为DateTime

    # 生成验证码
    def generate_confirmation_token(self, expiration=3600):
        s = Serializer(current_app.config['SECRET_KEY'])
        return s.dumps({'confirm': self.id})


# 标签数据库模型
class Tag(db.Model):
    __tablename__ = 'tag'
    id = db.Column(db.BigInteger, primary_key=True, autoincrement=True)
    name = db.Column(db.String(50), nullable=False)
    user_id = db.Column(db.BigInteger, db.ForeignKey('user.id'), nullable=False)
    create_time = db.Column(db.DateTime, default=datetime.utcnow)

    # 建立与User的关系
    user = db.relationship('User', backref=db.backref('tags', lazy=True))


# 任务数据库模型
class Task(db.Model):
    __tablename__ = 'task'
    id = db.Column(db.BigInteger, primary_key=True, autoincrement=True)
    title = db.Column(db.String(200), nullable=False, comment='任务标题')
    description = db.Column(db.Text, comment='任务描述')
    status = db.Column(db.String(20), default='待办', comment='状态：待办/已完成')
    create_time = db.Column(db.DateTime, default=datetime.utcnow)  # 修正为DateTime
    update_time = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)  # 修正为DateTime
    user_id = db.Column(db.BigInteger, db.ForeignKey('user.id'), comment='用户ID')
    tag_id = db.Column(db.BigInteger, db.ForeignKey('tag.id'), nullable=True, comment='标签ID')

    # 建立与User的关系
    user = db.relationship('User', backref=db.backref('tasks', lazy=True))
    # 建立与Tag的关系
    tag = db.relationship('Tag', backref=db.backref('tasks', lazy=True))
