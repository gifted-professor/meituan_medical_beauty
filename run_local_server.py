import os

from app import create_app


os.environ.setdefault("DATABASE_URL", "sqlite:///meituan_medical_beauty.db")

app = create_app()
app.run(host="127.0.0.1", port=5001, debug=False, use_reloader=False)
