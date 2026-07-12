from datetime import datetime

import json
from flask import render_template, request, session

from app import application, db
from app.Pagination import Pagination
from app.decorators import login_required
from app.models import User, Task, Tag

# 登录页面
@application.route('/loginView')
def loginView():
    return render_template("login.html")

# 登录
@application.route('/login', methods=['POST'])
def login():
    username = request.form.get('username')
    password = request.form.get('password')
    user = User.query.filter(User.username == username, User.password == password).first()
    if user:
        session['username'] = user.username
        session['user_id'] = user.id
        session.permanent = True
        return json.dumps({"code": 200, "msg": "登录成功"})
    else:
        return json.dumps({"code": 401, "msg": "账号或密码错误！"})

# 注册页面
@application.route('/registerView')
def registerView():
    return render_template("register.html")

# 注册
@application.route('/registe', methods=['POST'])
def register():
    username = request.form.get("username")
    password = request.form.get("password")
    user = User.query.filter(User.username == username).first()
    if user:
        return json.dumps({"code": 401, "msg": "用户名已存在！"})
    else:
        user = User(username=username, password=password, create_time=datetime.now(), update_time=datetime.now())
        db.session.add(user)
        db.session.commit()
        return json.dumps({"code": 200, "msg": "注册成功！"})

# 退出登录
@application.route('/logout')
def logout():
    session.clear()
    return render_template("login.html")

# 修改密码
@application.route('/changePassword', methods=['POST'])
def changePassword():
    username = session['username']
    oldPassword = request.form.get("oldPassword")
    newPassword = request.form.get("newPassword")
    user = User.query.filter(User.username == username).first()

    if user.password != oldPassword:
        return json.dumps({"code": 401, "msg": "旧密码无效！"})
    else:
        user.password = newPassword
        db.session.commit()
        return json.dumps({"code": 200, "msg": "修改成功！"})


# ==================== 3. 首页 ====================

# 内部函数：获取仪表盘数据
def _get_dashboard_data(user_id):
    from sqlalchemy import func
    total = Task.query.filter(Task.user_id == user_id).count()
    todo  = Task.query.filter(Task.user_id == user_id, Task.status == '待办').count()
    done  = Task.query.filter(Task.user_id == user_id, Task.status == '已完成').count()
    completion_rate = round(done / total * 100) if total > 0 else 0
    recent_tasks = Task.query.filter(Task.user_id == user_id).order_by(Task.update_time.desc()).limit(5).all()

    # 按标签统计任务数量（包含未分类）
    tagged_rows = (
        db.session.query(Tag.name, func.count(Task.id))
        .join(Task, Task.tag_id == Tag.id)
        .filter(Tag.user_id == user_id)
        .group_by(Tag.id, Tag.name)
        .all()
    )
    untagged_count = Task.query.filter(Task.user_id == user_id, Task.tag_id == None).count()
    tag_stats = [{'name': r[0], 'count': r[1]} for r in tagged_rows]
    if untagged_count > 0:
        tag_stats.append({'name': '未分类', 'count': untagged_count})

    return dict(
        total=total, todo=todo, done=done,
        completion_rate=completion_rate,
        recent_tasks=recent_tasks,
        tag_stats=tag_stats,
        max_tag_count=max((s['count'] for s in tag_stats), default=1)
    )


# 默认路由
@application.route('/')
@login_required
def default():
    return render_template("index.html", **_get_dashboard_data(session['user_id']))


# 首页（含统计数据）
@application.route('/index')
@login_required
def index():
    return render_template("index.html", **_get_dashboard_data(session['user_id']))


# ==================== 4. 任务管理 ====================

# 任务列
@application.route('/tasks')
@login_required
def tasks():
    page_num = int(request.args.get("page", 1))

    title = request.args.get("title")
    status = request.args.get("status")
    tag_id = request.args.get("tag_id")

    condition = {
        "title": title if title else "",
        "status": status if status else "",
        "tag_id": tag_id if tag_id else "",
    }

    user_id = session['user_id']
    query = Task.query.filter(Task.user_id == user_id)

    if title is not None and len(title) > 0:
        query = query.filter(Task.title.like(f'%{title}%'))

    if status is not None and len(status) > 0:
        query = query.filter(Task.status == status)

    if tag_id is not None and len(tag_id) > 0:
        query = query.filter(Task.tag_id == tag_id)

    totals = query.count()
    pagination = Pagination(page_num, totals)

    if totals != 0:
        data_list = query.order_by(Task.create_time.desc()).offset(pagination["offset"]).limit(pagination["page_size"]).all()
    else:
        data_list = []
    pagination["data_list"] = data_list

    # 加载当前用户的所有标签，用于页面搜索下拉菜单
    tag_list = Tag.query.filter(Tag.user_id == user_id).order_by(Tag.create_time.desc()).all()

    return render_template("tasks.html", pagination=pagination, condition=condition, tag_list=tag_list)


# 新增任务 - 表单页
@application.route('/addTaskFrag')
@login_required
def addTaskFrag():
    user_id = session['user_id']
    tag_list = Tag.query.filter(Tag.user_id == user_id).order_by(Tag.create_time.desc()).all()
    return render_template("addTaskFrag.html", tag_list=tag_list)


# 新增任务 - 提交
@application.route('/addTask', methods=['POST'])
@login_required
def addTask():
    title = request.form.get("title")
    description = request.form.get("description")
    status = request.form.get("status")
    tag_id = request.form.get("tag_id")
    user_id = session['user_id']

    if not title:
        return json.dumps({"code": 401, "msg": "任务标题不能为空！"})

    try:
        task = Task(
            title=title,
            description=description,
            status=status if status else '待办',
            user_id=user_id,
            tag_id=int(tag_id) if (tag_id and tag_id.strip() != "") else None,
            create_time=datetime.now(),
            update_time=datetime.now()
        )
        db.session.add(task)
        db.session.commit()
        return json.dumps({"code": 200, "msg": "添加成功！"})
    except Exception as e:
        print(e)
        return json.dumps({"code": 401, "msg": "添加失败！"})


# 编辑任务 - 表单页
@application.route('/editTaskFrag')
@login_required
def editTaskFrag():
    id = request.args.get("id")
    user_id = session['user_id']
    task = Task.query.filter(Task.id == id).first()
    tag_list = Tag.query.filter(Tag.user_id == user_id).order_by(Tag.create_time.desc()).all()
    return render_template("editTaskFrag.html", task=task, tag_list=tag_list)


# 编辑任务 - 提交
@application.route('/updateTask', methods=['POST'])
@login_required
def updateTask():
    id = request.form.get("id")
    title = request.form.get("title")
    description = request.form.get("description")
    status = request.form.get("status")
    tag_id = request.form.get("tag_id")

    if not title:
        return json.dumps({"code": 401, "msg": "任务标题不能为空！"})

    try:
        task = Task.query.filter(Task.id == id).first()
        if task:
            task.title = title
            task.description = description
            task.status = status
            task.tag_id = int(tag_id) if (tag_id and tag_id.strip() != "") else None
            task.update_time = datetime.now()
            db.session.commit()
            return json.dumps({"code": 200, "msg": "更新成功！"})
        else:
            return json.dumps({"code": 401, "msg": "任务不存在！"})
    except Exception as e:
        print(e)
        return json.dumps({"code": 401, "msg": "更新失败！"})


# 更新任务状态
@application.route('/updateTaskStatus', methods=['POST'])
@login_required
def updateTaskStatus():
    id = request.form.get("id")
    status = request.form.get("status")

    try:
        task = Task.query.filter(Task.id == id).first()
        if task:
            task.status = status
            task.update_time = datetime.now()
            db.session.commit()
            return json.dumps({"code": 200, "msg": "状态更新成功！"})
        else:
            return json.dumps({"code": 401, "msg": "任务不存在！"})
    except Exception as e:
        print(e)
        return json.dumps({"code": 401, "msg": "状态更新失败！"})


# 删除任务
@application.route('/deleteTask', methods=['GET'])
@login_required
def deleteTask():
    try:
        id = request.args.get("id")
        Task.query.filter(Task.id == id).delete()
        db.session.commit()
        return json.dumps({'code': 200, 'msg': '删除成功!', 'data': None})
    except Exception as e:
        print(e)
        return json.dumps({'code': 401, 'msg': '删除失败!', 'data': None})


# ==================== 5. 任务标签管理 ====================

# 标签列表页
@application.route('/tags')
@login_required
def tags():
    user_id = session['user_id']
    tag_list = Tag.query.filter(Tag.user_id == user_id).order_by(Tag.create_time.desc()).all()
    return render_template("tags.html", tag_list=tag_list)


# 新增标签
@application.route('/addTag', methods=['POST'])
@login_required
def addTag():
    name = request.form.get("name")
    user_id = session['user_id']

    if not name:
        return json.dumps({"code": 401, "msg": "标签名称不能为空！"})

    existing = Tag.query.filter(Tag.user_id == user_id, Tag.name == name).first()
    if existing:
        return json.dumps({"code": 401, "msg": "该分类标签已存在！"})

    try:
        tag = Tag(name=name, user_id=user_id, create_time=datetime.now())
        db.session.add(tag)
        db.session.commit()
        return json.dumps({"code": 200, "msg": "添加成功！"})
    except Exception as e:
        print(e)
        return json.dumps({"code": 401, "msg": "添加失败！"})


# 修改标签
@application.route('/updateTag', methods=['POST'])
@login_required
def updateTag():
    id = request.form.get("id")
    name = request.form.get("name")
    user_id = session['user_id']

    if not name:
        return json.dumps({"code": 401, "msg": "标签名称不能为空！"})

    existing = Tag.query.filter(Tag.user_id == user_id, Tag.name == name, Tag.id != id).first()
    if existing:
        return json.dumps({"code": 401, "msg": "该分类标签已存在！"})

    try:
        tag = Tag.query.filter(Tag.id == id).first()
        if tag:
            tag.name = name
            db.session.commit()
            return json.dumps({"code": 200, "msg": "更新成功！"})
        else:
            return json.dumps({"code": 401, "msg": "标签不存在！"})
    except Exception as e:
        print(e)
        return json.dumps({"code": 401, "msg": "更新失败！"})


# 删除标签
@application.route('/deleteTag', methods=['GET'])
@login_required
def deleteTag():
    try:
        id = request.args.get("id")
        # 数据库已经配置了 ON DELETE SET NULL 外键，因此这里安全直接删除
        Tag.query.filter(Tag.id == id).delete()
        db.session.commit()
        return json.dumps({'code': 200, 'msg': '删除成功!', 'data': None})
    except Exception as e:
        print(e)
        return json.dumps({'code': 401, 'msg': '删除失败!', 'data': None})

