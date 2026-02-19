from flask import Blueprint, request, jsonify
from flask_jwt_extended import JWTManager, create_access_token
from werkzeug.security import generate_password_hash, check_password_hash
from ..models import db, User
from ..config import Config
from flask import current_app

auth_bp = Blueprint("auth_bp", __name__)

@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json() or {}
    required = ["name", "email", "password", "role"]
    if not all(k in data for k in required):
        return jsonify({"error": "missing fields"}), 400
    if User.query.filter_by(email=data["email"]).first():
        return jsonify({"error": "exists"}), 409
    user = User(
        name=data["name"],
        email=data["email"],
        password=generate_password_hash(data["password"]),
        role=data["role"],
        experience_level=data.get("experience_level",""),
        availability=data.get("availability",""),
    )
    db.session.add(user)
    db.session.commit()
    return jsonify({"message": "registered"}), 201

@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json() or {}
    user = User.query.filter_by(email=data.get("email")).first()
    if not user or not check_password_hash(user.password, data.get("password","")):
        return jsonify({"error": "invalid credentials"}), 401
    claims = {"role": user.role, "email": user.email}
    token = create_access_token(identity=user.id, additional_claims=claims)
    return jsonify({"access_token": token, "role": user.role})
