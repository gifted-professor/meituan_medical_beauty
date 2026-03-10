import os
from flask import Flask, redirect, url_for, flash, request
from flask_login import LoginManager, current_user, logout_user
from config import Config
from models import db


login_manager = LoginManager()
login_manager.login_view = 'auth.login'
login_manager.login_message = '请先登录'


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # 确保上传目录存在
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

    # 初始化扩展
    db.init_app(app)
    login_manager.init_app(app)

    # 用户加载回调
    from models.user import User

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    # 注册蓝图
    from routes.auth import auth_bp
    from routes.user import user_bp
    from routes.admin import admin_bp

    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(user_bp)
    app.register_blueprint(admin_bp, url_prefix='/admin')

    @app.before_request
    def check_user_status():
        if not current_user.is_authenticated:
            return None

        # 禁用用户下次请求即失效会话，避免继续访问系统
        if getattr(current_user, 'status', 1) != 1:
            logout_user()
            flash('账号已被禁用，请联系管理员', 'warning')
            # 避免在登录/注册页反复重定向
            if request.endpoint not in ('auth.login', 'auth.register'):
                return redirect(url_for('auth.login'))
        return None

    return app


if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5001)
