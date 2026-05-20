import os
from flask import Flask
from flask_cors import CORS
from flask_jwt_extended import JWTManager

from config import Config
from db import init_db
from routes.auth import auth_bp
from routes.chat import chat_bp

app = Flask(__name__)
app.config.from_object(Config)

# Allow requests from Vercel frontend
allowed_origins = os.getenv("ALLOWED_ORIGINS", "*").split(",")
CORS(app, resources={r"/api/*": {"origins": allowed_origins}})

JWTManager(app)

app.register_blueprint(auth_bp, url_prefix="/api/auth")
app.register_blueprint(chat_bp, url_prefix="/api")

# Init DB on startup
with app.app_context():
    init_db()

if __name__ == "__main__":
    app.run(debug=False, port=5000)
