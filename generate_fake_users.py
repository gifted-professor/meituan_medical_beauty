"""
假用户数据生成脚本
用法: python generate_fake_users.py
功能: 向数据库插入 10 条测试用户（2 名管理员 + 8 名普通用户）
"""
import os
import sys
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import create_app
from models import db
from models.user import User

FAKE_USERS = [
    # role, username,   password,    name,   status, created_at
    ('admin', 'admin2',  'Admin@2024', '王浩',  1, datetime(2024, 1, 10, 9, 0, 0)),
    ('user',  'zhangwei', 'Zw123456',  '张伟',  1, datetime(2024, 2, 3, 10, 15, 0)),
    ('user',  'lina001',  'Li@88888',  '李娜',  1, datetime(2024, 2, 14, 14, 30, 0)),
    ('user',  'liuyang',  'Liu@2024',  '刘洋',  1, datetime(2024, 3, 5, 8, 45, 0)),
    ('user',  'chenjing', 'Cj#99999',  '陈静',  1, datetime(2024, 3, 20, 16, 0, 0)),
    ('user',  'yangguang', 'Yg@5678',  '杨光',  1, datetime(2024, 4, 8, 11, 20, 0)),
    ('user',  'zhaomin',  'Zm!2024',   '赵敏',  0, datetime(2024, 5, 1, 9, 30, 0)),   # 已禁用
    ('user',  'zhouting', 'Zt@7890',   '周婷',  1, datetime(2024, 6, 18, 13, 0, 0)),
    ('user',  'wulei2024', 'Wl#1234',  '吴磊',  1, datetime(2024, 7, 22, 15, 45, 0)),
    ('user',  'xuqian',   'Xq@4321',   '徐倩',  1, datetime(2024, 8, 30, 10, 0, 0)),
]


def generate():
    app = create_app()
    with app.app_context():
        added = 0
        skipped = 0
        for role, username, password, name, status, created_at in FAKE_USERS:
            if User.query.filter_by(username=username).first():
                print(f'  [跳过] {username} 已存在')
                skipped += 1
                continue
            u = User(username=username, name=name, role=role,
                     status=status, created_at=created_at)
            u.set_password(password)
            db.session.add(u)
            added += 1
            role_label = '管理员' if role == 'admin' else '普通用户'
            status_label = '启用' if status == 1 else '禁用'
            print(f'  [添加] {username} / {password}  ({role_label}, {name}, {status_label})')

        db.session.commit()
        print(f'\n完成：新增 {added} 条，跳过 {skipped} 条')
        print('\n账号汇总（可直接用于登录测试）：')
        print(f'{"用户名":<14} {"密码":<12} {"角色":<8} {"姓名":<6} {"状态"}')
        print('-' * 52)
        for role, username, password, name, status, _ in FAKE_USERS:
            role_label = '管理员' if role == 'admin' else '普通用户'
            status_label = '启用' if status == 1 else '已禁用'
            print(f'{username:<14} {password:<12} {role_label:<8} {name:<6} {status_label}')


if __name__ == '__main__':
    generate()
