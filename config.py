import os
class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key")  # не пустой!
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL", "sqlite:///habit.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    WTF_CSRF_TIME_LIMIT = None  # чтобы токен не протухал во время разработки

