from . import db


class MedicalBeautyData(db.Model):
    __tablename__ = 'medical_beauty_data'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    platform = db.Column(db.String(20), comment='平台')
    city = db.Column(db.String(20), index=True, comment='城市')
    category = db.Column(db.String(30), index=True, comment='项目品类')
    sub_category = db.Column(db.String(30), comment='项目子类')
    project_name = db.Column(db.String(200), comment='项目名称')
    list_price = db.Column(db.Numeric(10, 2), comment='标价')
    actual_price = db.Column(db.Numeric(10, 2), comment='到手价')
    discount_rate = db.Column(db.Numeric(5, 4), comment='折扣率')
    monthly_sales = db.Column(db.Integer, default=0, comment='月销量')
    review_count = db.Column(db.Integer, default=0, comment='评价数')
    rating = db.Column(db.Numeric(3, 2), comment='评分')
    installment = db.Column(db.SmallInteger, default=0, comment='是否分期')
    new_customer = db.Column(db.SmallInteger, default=0, comment='新客标识')
    store_type = db.Column(db.String(10), comment='门店类型')
    channel = db.Column(db.String(20), comment='渠道')
    activity_tag = db.Column(db.String(30), comment='活动标签')
    price_diff = db.Column(db.Numeric(10, 2), comment='价差')
    price_range = db.Column(db.String(20), index=True, comment='价格带')
