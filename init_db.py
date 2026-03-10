"""
数据库初始化脚本
用法: python init_db.py
功能: 创建数据库表、导入Excel数据、创建默认管理员账号
"""
import os
import sys
import pandas as pd

# 将项目目录加入 sys.path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import create_app
from models import db
from models.user import User
from models.medical_beauty import MedicalBeautyData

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


def init_database(excel_path=None):
    app = create_app()

    with app.app_context():
        # 创建所有表
        db.create_all()
        print('[1/3] 数据库表创建成功')

        # 创建默认管理员账号
        if not User.query.filter_by(username='admin').first():
            admin = User(username='admin', name='管理员', role='admin', status=1)
            admin.set_password('admin123')
            db.session.add(admin)
            db.session.commit()
            print('[2/3] 默认管理员账号创建成功 (admin / admin123)')
        else:
            print('[2/3] 管理员账号已存在，跳过')

        # 导入 Excel 数据
        if excel_path and os.path.exists(excel_path):
            existing_count = MedicalBeautyData.query.count()
            if existing_count > 0:
                print(f'[3/3] 数据库中已有 {existing_count} 条数据，跳过导入')
                print('     如需重新导入，请先清空 medical_beauty_data 表')
                return

            print(f'[3/3] 正在导入数据: {excel_path}')
            df = pd.read_excel(excel_path)
            df.rename(columns=COLUMN_MAP, inplace=True)

            # 清理数据: 将 NaN 替换为合适的默认值
            df['monthly_sales'] = df['monthly_sales'].fillna(0).astype(int)
            df['review_count'] = df['review_count'].fillna(0).astype(int)
            df['installment'] = df['installment'].fillna(0).astype(int)
            df['new_customer'] = df['new_customer'].fillna(0).astype(int)

            # 批量插入，每 500 条提交一次
            batch_size = 500
            records = df.to_dict('records')
            total = len(records)

            for i in range(0, total, batch_size):
                batch = records[i:i + batch_size]
                db.session.bulk_insert_mappings(MedicalBeautyData, batch)
                db.session.commit()
                progress = min(i + batch_size, total)
                print(f'     已导入 {progress}/{total} 条 ({progress * 100 // total}%)')

            print(f'     数据导入完成，共 {total} 条')
        else:
            print('[3/3] 未指定 Excel 文件或文件不存在，跳过数据导入')


if __name__ == '__main__':
    # 默认查找同级目录下的 Excel 文件
    default_excel = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        '..', '副本美团_医美(1).xlsx'
    )
    excel = sys.argv[1] if len(sys.argv) > 1 else default_excel
    init_database(excel)
