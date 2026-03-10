import os
from flask import Blueprint, render_template, request, jsonify, current_app, flash, redirect, url_for
from flask_login import login_required, current_user
from sqlalchemy import func
from models import db
from models.medical_beauty import MedicalBeautyData
from models.feedback import Feedback
from werkzeug.utils import secure_filename

user_bp = Blueprint('user', __name__)


# ==================== 页面路由 ====================

@user_bp.route('/')
@login_required
def index():
    """用户首页仪表盘"""
    return render_template('user/index.html')


@user_bp.route('/category')
@login_required
def category():
    """按品类查看"""
    categories = db.session.query(MedicalBeautyData.category).distinct().all()
    categories = sorted([c[0] for c in categories if c[0]])
    return render_template('user/category.html', categories=categories)


@user_bp.route('/city')
@login_required
def city():
    """按城市查看"""
    cities = db.session.query(MedicalBeautyData.city).distinct().all()
    cities = sorted([c[0] for c in cities if c[0]])
    return render_template('user/city.html', cities=cities)


@user_bp.route('/price')
@login_required
def price():
    """按价格带查看"""
    ranges = db.session.query(MedicalBeautyData.price_range).distinct().all()
    ranges = [r[0] for r in ranges if r[0]]
    # 按数字排序
    def sort_key(r):
        try:
            return int(r.split('-')[0].replace('+', '').replace('以上', ''))
        except (ValueError, IndexError):
            return 0
    ranges.sort(key=sort_key)
    return render_template('user/price.html', price_ranges=ranges)


@user_bp.route('/feedback', methods=['GET', 'POST'])
@login_required
def feedback():
    """留言反馈"""
    if request.method == 'POST':
        content = request.form.get('content', '').strip()
        if not content:
            flash('留言内容不能为空', 'danger')
            return redirect(url_for('user.feedback'))

        image_path = None
        file = request.files.get('image')
        if file and file.filename:
            filename = secure_filename(file.filename)
            # 加上用户ID前缀避免重名
            filename = f'{current_user.id}_{filename}'
            filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            image_path = f'uploads/{filename}'

        fb = Feedback(user_id=current_user.id, content=content, image_path=image_path)
        db.session.add(fb)
        db.session.commit()
        flash('留言提交成功', 'success')
        return redirect(url_for('user.feedback'))

    feedbacks = Feedback.query.filter_by(user_id=current_user.id)\
        .order_by(Feedback.created_at.desc()).all()
    return render_template('user/feedback.html', feedbacks=feedbacks)


# ==================== 图表数据API ====================

@user_bp.route('/api/chart/overview')
@login_required
def api_overview():
    """首页概览数据"""
    total_projects = MedicalBeautyData.query.count()
    total_sales = db.session.query(func.sum(MedicalBeautyData.monthly_sales)).scalar() or 0
    avg_rating = db.session.query(func.avg(MedicalBeautyData.rating)).scalar() or 0
    avg_discount = db.session.query(func.avg(MedicalBeautyData.discount_rate)).scalar() or 0

    # 热门品类TOP5
    top_categories = db.session.query(
        MedicalBeautyData.category,
        func.sum(MedicalBeautyData.monthly_sales).label('total_sales')
    ).group_by(MedicalBeautyData.category)\
     .order_by(func.sum(MedicalBeautyData.monthly_sales).desc())\
     .limit(5).all()

    # 城市销量排名TOP10
    top_cities = db.session.query(
        MedicalBeautyData.city,
        func.sum(MedicalBeautyData.monthly_sales).label('total_sales')
    ).group_by(MedicalBeautyData.city)\
     .order_by(func.sum(MedicalBeautyData.monthly_sales).desc())\
     .limit(10).all()

    # 价格带分布
    price_dist = db.session.query(
        MedicalBeautyData.price_range,
        func.count(MedicalBeautyData.id).label('count')
    ).group_by(MedicalBeautyData.price_range).all()

    # 门店类型对比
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
            'avg_discount': round(float(avg_discount), 4),
        },
        'top_categories': {
            'names': [c[0] for c in top_categories],
            'values': [int(c[1]) for c in top_categories],
        },
        'top_cities': {
            'names': [c[0] for c in top_cities],
            'values': [int(c[1]) for c in top_cities],
        },
        'price_distribution': {
            'data': [{'name': p[0] or '未知', 'value': int(p[1])} for p in price_dist],
        },
        'store_distribution': {
            'data': [{'name': s[0] or '未知', 'value': int(s[1]), 'sales': int(s[2] or 0)} for s in store_dist],
        },
    })


@user_bp.route('/api/chart/category')
@login_required
def api_category():
    """品类维度图表数据"""
    cat = request.args.get('category', '')
    if not cat:
        return jsonify({'error': '请选择品类'}), 400

    # 子类销量分布
    sub_sales = db.session.query(
        MedicalBeautyData.sub_category,
        func.sum(MedicalBeautyData.monthly_sales).label('total_sales')
    ).filter(MedicalBeautyData.category == cat)\
     .group_by(MedicalBeautyData.sub_category)\
     .order_by(func.sum(MedicalBeautyData.monthly_sales).desc()).all()

    # 子类平均价格
    sub_price = db.session.query(
        MedicalBeautyData.sub_category,
        func.avg(MedicalBeautyData.actual_price).label('avg_price')
    ).filter(MedicalBeautyData.category == cat)\
     .group_by(MedicalBeautyData.sub_category)\
     .order_by(func.avg(MedicalBeautyData.actual_price).desc()).all()

    # 评分分布
    rating_dist = db.session.query(
        MedicalBeautyData.rating,
        func.count(MedicalBeautyData.id).label('count')
    ).filter(MedicalBeautyData.category == cat)\
     .group_by(MedicalBeautyData.rating)\
     .order_by(MedicalBeautyData.rating).all()

    return jsonify({
        'sub_sales': {
            'names': [s[0] or '其他' for s in sub_sales],
            'values': [int(s[1]) for s in sub_sales],
        },
        'sub_price': {
            'names': [s[0] or '其他' for s in sub_price],
            'values': [round(float(s[1]), 2) for s in sub_price],
        },
        'rating_dist': {
            'ratings': [float(r[0]) for r in rating_dist if r[0] is not None],
            'counts': [int(r[1]) for r in rating_dist if r[0] is not None],
        },
    })


@user_bp.route('/api/chart/city')
@login_required
def api_city():
    """城市维度图表数据"""
    city_name = request.args.get('city', '')
    if not city_name:
        return jsonify({'error': '请选择城市'}), 400

    # 品类销量分布
    cat_sales = db.session.query(
        MedicalBeautyData.category,
        func.sum(MedicalBeautyData.monthly_sales).label('total_sales')
    ).filter(MedicalBeautyData.city == city_name)\
     .group_by(MedicalBeautyData.category)\
     .order_by(func.sum(MedicalBeautyData.monthly_sales).desc()).all()

    # 价格带分布
    price_dist = db.session.query(
        MedicalBeautyData.price_range,
        func.count(MedicalBeautyData.id).label('count')
    ).filter(MedicalBeautyData.city == city_name)\
     .group_by(MedicalBeautyData.price_range).all()

    # 门店类型对比
    store_dist = db.session.query(
        MedicalBeautyData.store_type,
        func.count(MedicalBeautyData.id).label('count'),
        func.sum(MedicalBeautyData.monthly_sales).label('total_sales')
    ).filter(MedicalBeautyData.city == city_name)\
     .group_by(MedicalBeautyData.store_type).all()

    return jsonify({
        'category_sales': {
            'names': [c[0] for c in cat_sales],
            'values': [int(c[1]) for c in cat_sales],
        },
        'price_distribution': {
            'data': [{'name': p[0] or '未知', 'value': int(p[1])} for p in price_dist],
        },
        'store_distribution': {
            'data': [{'name': s[0] or '未知', 'value': int(s[1]), 'sales': int(s[2] or 0)} for s in store_dist],
        },
    })


@user_bp.route('/api/chart/price')
@login_required
def api_price():
    """价格带维度图表数据"""
    pr = request.args.get('price_range', '')
    if not pr:
        return jsonify({'error': '请选择价格带'}), 400

    # 品类分布
    cat_dist = db.session.query(
        MedicalBeautyData.category,
        func.count(MedicalBeautyData.id).label('count')
    ).filter(MedicalBeautyData.price_range == pr)\
     .group_by(MedicalBeautyData.category)\
     .order_by(func.count(MedicalBeautyData.id).desc()).all()

    # 城市分布
    city_dist = db.session.query(
        MedicalBeautyData.city,
        func.count(MedicalBeautyData.id).label('count')
    ).filter(MedicalBeautyData.price_range == pr)\
     .group_by(MedicalBeautyData.city)\
     .order_by(func.count(MedicalBeautyData.id).desc()).limit(10).all()

    # 折扣率分布
    discount_dist = db.session.query(
        MedicalBeautyData.discount_rate,
        func.count(MedicalBeautyData.id).label('count')
    ).filter(MedicalBeautyData.price_range == pr)\
     .group_by(MedicalBeautyData.discount_rate)\
     .order_by(MedicalBeautyData.discount_rate).all()

    return jsonify({
        'category_distribution': {
            'names': [c[0] for c in cat_dist],
            'values': [int(c[1]) for c in cat_dist],
        },
        'city_distribution': {
            'names': [c[0] for c in city_dist],
            'values': [int(c[1]) for c in city_dist],
        },
        'discount_distribution': {
            'rates': [float(d[0]) for d in discount_dist if d[0] is not None],
            'counts': [int(d[1]) for d in discount_dist if d[0] is not None],
        },
    })
