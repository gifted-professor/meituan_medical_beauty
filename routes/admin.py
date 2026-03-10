import os
from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app, jsonify
from flask_login import login_required, current_user
from functools import wraps
from sqlalchemy import func
import pandas as pd
from werkzeug.utils import secure_filename
from models import db
from models.user import User
from models.medical_beauty import MedicalBeautyData
from models.feedback import Feedback

admin_bp = Blueprint('admin', __name__)

# Excel 列名 → 数据库字段名映射
COLUMN_MAP = {
    '平台': 'platform',
    '城市': 'city',
    '项目品类': 'category',
    '项目子类': 'sub_category',
    '项目名称': 'project_name',
    '标价': 'list_price',
    '到手价': 'actual_price',
    '折扣率': 'discount_rate',
    '月销量': 'monthly_sales',
    '评价数': 'review_count',
    '评分': 'rating',
    '是否分期': 'installment',
    '新客标识': 'new_customer',
    '门店类型': 'store_type',
    '渠道': 'channel',
    '活动标签': 'activity_tag',
    '价差': 'price_diff',
    '价格带': 'price_range',
}


def admin_required(f):
    """管理员权限装饰器"""
    @wraps(f)
    @login_required
    def decorated(*args, **kwargs):
        if not current_user.is_admin:
            flash('您没有管理员权限', 'danger')
            return redirect(url_for('user.index'))
        return f(*args, **kwargs)
    return decorated


@admin_bp.route('/')
@admin_required
def dashboard():
    """管理员首页"""
    total_users = User.query.count()
    total_data = MedicalBeautyData.query.count()
    total_feedbacks = Feedback.query.count()
    total_cities = db.session.query(func.count(func.distinct(MedicalBeautyData.city))).scalar() or 0
    total_categories = db.session.query(func.count(func.distinct(MedicalBeautyData.category))).scalar() or 0

    return render_template('admin/dashboard.html',
                           total_users=total_users,
                           total_data=total_data,
                           total_feedbacks=total_feedbacks,
                           total_cities=total_cities,
                           total_categories=total_categories)


@admin_bp.route('/users')
@admin_required
def users():
    """用户管理"""
    all_users = User.query.order_by(User.created_at.desc()).all()
    return render_template('admin/users.html', users=all_users)


@admin_bp.route('/users/toggle/<int:user_id>', methods=['POST'])
@admin_required
def toggle_user(user_id):
    """启用/禁用用户"""
    user = User.query.get_or_404(user_id)
    if user.id == current_user.id:
        return jsonify({'success': False, 'message': '不能禁用自己的账号'}), 400

    user.status = 0 if user.status == 1 else 1
    db.session.commit()
    status_text = '启用' if user.status == 1 else '禁用'
    return jsonify({'success': True, 'message': f'用户已{status_text}', 'status': user.status})


@admin_bp.route('/users/role/toggle/<int:user_id>', methods=['POST'])
@admin_required
def toggle_user_role(user_id):
    """切换用户角色（管理员/普通用户）"""
    user = User.query.get_or_404(user_id)
    if user.id == current_user.id:
        return jsonify({'success': False, 'message': '不能修改自己的角色'}), 400

    user.role = 'user' if user.role == 'admin' else 'admin'
    db.session.commit()
    role_text = '管理员' if user.role == 'admin' else '普通用户'
    return jsonify({'success': True, 'message': f'角色已更新为{role_text}', 'role': user.role})


@admin_bp.route('/data', methods=['GET', 'POST'])
@admin_required
def data():
    """数据管理"""
    if request.method == 'POST':
        action = request.form.get('action')

        if action == 'upload':
            file = request.files.get('file')
            if not file or not file.filename:
                flash('请选择文件', 'danger')
                return redirect(url_for('admin.data'))

            if not file.filename.endswith(('.xlsx', '.xls')):
                flash('请上传 Excel 文件 (.xlsx/.xls)', 'danger')
                return redirect(url_for('admin.data'))

            filename = secure_filename(file.filename)
            filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)

            try:
                df = pd.read_excel(filepath)
                df.rename(columns=COLUMN_MAP, inplace=True)

                df['monthly_sales'] = df['monthly_sales'].fillna(0).astype(int)
                df['review_count'] = df['review_count'].fillna(0).astype(int)
                df['installment'] = df['installment'].fillna(0).astype(int)
                df['new_customer'] = df['new_customer'].fillna(0).astype(int)

                records = df.to_dict('records')
                batch_size = 500
                for i in range(0, len(records), batch_size):
                    batch = records[i:i + batch_size]
                    db.session.bulk_insert_mappings(MedicalBeautyData, batch)
                    db.session.commit()

                flash(f'成功导入 {len(records)} 条数据', 'success')
            except Exception as e:
                flash(f'导入失败: {str(e)}', 'danger')
            finally:
                if os.path.exists(filepath):
                    os.remove(filepath)

        elif action == 'clear':
            MedicalBeautyData.query.delete()
            db.session.commit()
            flash('数据已清空', 'success')

        return redirect(url_for('admin.data'))

    # GET: 展示数据统计
    total = MedicalBeautyData.query.count()
    city_stats = db.session.query(
        MedicalBeautyData.city, func.count(MedicalBeautyData.id)
    ).group_by(MedicalBeautyData.city).all()
    category_stats = db.session.query(
        MedicalBeautyData.category, func.count(MedicalBeautyData.id)
    ).group_by(MedicalBeautyData.category).all()

    return render_template('admin/data.html',
                           total=total,
                           city_stats=city_stats,
                           category_stats=category_stats)


@admin_bp.route('/profile', methods=['GET', 'POST'])
@admin_required
def profile():
    """个人中心"""
    if request.method == 'POST':
        action = request.form.get('action')

        if action == 'update_info':
            name = request.form.get('name', '').strip()
            if name:
                current_user.name = name
                db.session.commit()
                flash('信息更新成功', 'success')

        elif action == 'change_password':
            old_pwd = request.form.get('old_password', '')
            new_pwd = request.form.get('new_password', '')
            confirm = request.form.get('confirm_password', '')

            if not current_user.check_password(old_pwd):
                flash('原密码不正确', 'danger')
            elif new_pwd != confirm:
                flash('两次新密码不一致', 'danger')
            elif len(new_pwd) < 6:
                flash('新密码长度不能少于6位', 'danger')
            else:
                current_user.set_password(new_pwd)
                db.session.commit()
                flash('密码修改成功', 'success')

        return redirect(url_for('admin.profile'))

    return render_template('admin/profile.html')


@admin_bp.route('/settings', methods=['GET', 'POST'])
@admin_required
def settings():
    """系统设置"""
    if request.method == 'POST':
        flash('设置已保存', 'success')
        return redirect(url_for('admin.settings'))
    return render_template('admin/settings.html')


@admin_bp.route('/feedbacks')
@admin_required
def feedbacks():
    """查看所有留言"""
    all_feedbacks = Feedback.query.order_by(Feedback.created_at.desc()).all()
    return render_template('admin/feedbacks.html', feedbacks=all_feedbacks)


@admin_bp.route('/api/dashboard')
@admin_required
def api_dashboard():
    """管理后台大屏专用数据接口"""
    total_projects = MedicalBeautyData.query.count()
    total_sales = db.session.query(func.sum(MedicalBeautyData.monthly_sales)).scalar() or 0
    avg_rating = db.session.query(func.avg(MedicalBeautyData.rating)).scalar() or 0
    total_cities = db.session.query(func.count(func.distinct(MedicalBeautyData.city))).scalar() or 0
    total_categories = db.session.query(func.count(func.distinct(MedicalBeautyData.category))).scalar() or 0

    # 品类多维数据（雷达图），取 TOP6
    cat_stats = db.session.query(
        MedicalBeautyData.category,
        func.sum(MedicalBeautyData.monthly_sales).label('total_sales'),
        func.avg(MedicalBeautyData.rating).label('avg_rating'),
        func.avg(MedicalBeautyData.actual_price).label('avg_price'),
        func.avg(MedicalBeautyData.review_count).label('avg_reviews'),
        func.count(MedicalBeautyData.id).label('proj_count')
    ).group_by(MedicalBeautyData.category) \
     .order_by(func.sum(MedicalBeautyData.monthly_sales).desc()) \
     .limit(6).all()

    radar_indicators = [
        {'name': '月销量', 'max': 100},
        {'name': '平均评分', 'max': 100},
        {'name': '价格竞争力', 'max': 100},
        {'name': '用户热度', 'max': 100},
        {'name': '品类多样性', 'max': 100},
    ]
    radar_series = []
    if cat_stats:
        max_sales = max(c[1] or 0 for c in cat_stats) or 1
        max_reviews = max(c[4] or 0 for c in cat_stats) or 1
        max_price = max(c[3] or 0 for c in cat_stats) or 1
        max_count = max(c[5] or 0 for c in cat_stats) or 1
        for c in cat_stats:
            radar_series.append({
                'name': c[0] or '未知',
                'values': [
                    round((c[1] or 0) / max_sales * 100, 1),
                    round(float(c[2] or 0) / 5 * 100, 1),
                    round((1 - (c[3] or 0) / max_price) * 100, 1),
                    round((c[4] or 0) / max_reviews * 100, 1),
                    round((c[5] or 0) / max_count * 100, 1),
                ]
            })

    # 全品类矩形树图
    all_cat = db.session.query(
        MedicalBeautyData.category,
        func.sum(MedicalBeautyData.monthly_sales).label('total_sales')
    ).group_by(MedicalBeautyData.category) \
     .order_by(func.sum(MedicalBeautyData.monthly_sales).desc()).all()
    treemap_data = [{'name': c[0] or '未知', 'value': int(c[1] or 0)} for c in all_cat if c[0]]

    # 城市 TOP10
    top_cities = db.session.query(
        MedicalBeautyData.city,
        func.sum(MedicalBeautyData.monthly_sales).label('total_sales')
    ).group_by(MedicalBeautyData.city) \
     .order_by(func.sum(MedicalBeautyData.monthly_sales).desc()) \
     .limit(10).all()

    # 门店类型（按销量）
    store_dist = db.session.query(
        MedicalBeautyData.store_type,
        func.count(MedicalBeautyData.id).label('count'),
        func.sum(MedicalBeautyData.monthly_sales).label('total_sales')
    ).group_by(MedicalBeautyData.store_type).all()

    return jsonify({
        'overview': {
            'total_projects': total_projects,
            'total_sales': int(total_sales),
            'avg_rating': round(float(avg_rating), 2),
            'total_cities': total_cities,
            'total_categories': total_categories,
        },
        'radar': {
            'categories': [d['name'] for d in radar_series],
            'indicators': radar_indicators,
            'series': radar_series,
        },
        'treemap': treemap_data,
        'top_cities': {
            'names': [c[0] for c in top_cities],
            'values': [int(c[1] or 0) for c in top_cities],
        },
        'store_distribution': {
            'data': [{'name': s[0] or '未知', 'value': int(s[2] or 0)} for s in store_dist],
        },
    })
