class Config:
    SECRET_KEY = "olms_secret_key"

    SQLALCHEMY_DATABASE_URI = "sqlite:///library.db"

    SQLALCHEMY_TRACK_MODIFICATIONS = False