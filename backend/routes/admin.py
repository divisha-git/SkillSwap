from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt
from ..models import db, User, Skill
from ..config import Config

admin_bp = Blueprint("admin_bp", __name__, url_prefix="/admin")

def is_admin():
    email = get_jwt().get("email","")
    return email and Config.ADMIN_EMAIL and email.lower() == Config.ADMIN_EMAIL.lower()

@admin_bp.route("/verify-alumni", methods=["POST"])
@jwt_required()
def verify_alumni():
    if not is_admin():
        return jsonify({"error":"forbidden"}), 403
    data = request.get_json() or {}
    uid = int(data.get("alumni_id"))
    user = User.query.get(uid)
    if not user or user.role != "alumni":
        return jsonify({"error":"not found"}), 404
    return jsonify({"message":"alumni verified"})

@admin_bp.route("/remove-skill", methods=["POST"])
@jwt_required()
def remove_skill():
    if not is_admin():
        return jsonify({"error":"forbidden"}), 403
    data = request.get_json() or {}
    sid = int(data.get("skill_id"))
    s = Skill.query.get(sid)
    if not s:
        return jsonify({"error":"not found"}), 404
    db.session.delete(s)
    db.session.commit()
    return jsonify({"message":"skill removed"})

@admin_bp.route("/reports", methods=["GET"])
@jwt_required()
def reports():
    if not is_admin():
        return jsonify({"error":"forbidden"}), 403
    users_count = User.query.count()
    skills_count = Skill.query.count()
    return jsonify({"users":users_count,"skills":skills_count})
