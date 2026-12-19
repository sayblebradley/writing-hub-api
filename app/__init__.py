from flask import Flask, jsonify
import os
from dotenv import load_dotenv
load_dotenv()
from .extensions import db, migrate
from .main import main_bp
def create_app(config_name="development"):
    app = Flask(__name__)
    print("APP_NAME from env:", os.environ.get("APP_NAME"))
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///dev.db"
    db.init_app(app)
    migrate.init_app(app, db)
    app.register_blueprint(main_bp)
    return app
