from functools import wraps

from flask import session, render_template


def login_required(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        username = session.get('username')
        if username:
            return func(*args, **kwargs)
        else:
            return render_template("login.html")

    return wrapper
