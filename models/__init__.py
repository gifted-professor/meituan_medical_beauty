from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

from .user import User
from .medical_beauty import MedicalBeautyData
from .feedback import Feedback
