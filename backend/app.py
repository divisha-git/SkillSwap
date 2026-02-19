from flask import Flask, jsonify
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from .config import Config
from .models import db
from .routes.auth import auth_bp
from .routes.skills import skills_bp
from .routes.mentorship import mentorship_bp
from .routes.analytics import analytics_bp
from .routes.admin import admin_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)
    JWTManager(app)
    CORS(app, origins=Config.CORS_ORIGINS, supports_credentials=True)
    with app.app_context():
        db.create_all()
    app.register_blueprint(auth_bp)
    app.register_blueprint(skills_bp)
    app.register_blueprint(mentorship_bp)
    app.register_blueprint(analytics_bp)
    app.register_blueprint(admin_bp)
    @app.route("/health")
    def health():
        return jsonify({"status":"ok"})
    return app

app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
