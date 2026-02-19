from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt
from ..models import db, User, Skill, SkillSwapRequest
from ml.matching_model import get_best_matches

skills_bp = Blueprint("skills_bp", __name__)

@skills_bp.route("/add-skill", methods=["POST"])
@jwt_required()
def add_skill():
    data = request.get_json() or {}
    skill = Skill(
        user_id=get_jwt()["sub"],
        skill_name=data.get("skill_name",""),
        type=data.get("type","offered"),
    )
    db.session.add(skill)
    db.session.commit()
    return jsonify({"message": "skill added"})

@skills_bp.route("/users", methods=["GET"])
@jwt_required()
def list_users():
    users = User.query.all()
    return jsonify([{"id":u.id,"name":u.name,"role":u.role} for u in users])

@skills_bp.route("/skillswap/request", methods=["POST"])
@jwt_required()
def request_swap():
    data = request.get_json() or {}
    req = SkillSwapRequest(
        sender_id=get_jwt()["sub"],
        receiver_id=int(data.get("receiver_id")),
        skill=data.get("skill",""),
        status="pending",
    )
    db.session.add(req)
    db.session.commit()
    return jsonify({"message": "request sent"})

@skills_bp.route("/skillswap/requests", methods=["GET"])
@jwt_required()
def list_swaps():
    uid = get_jwt()["sub"]
    swaps = SkillSwapRequest.query.filter((SkillSwapRequest.sender_id==uid)|(SkillSwapRequest.receiver_id==uid)).all()
    return jsonify([{"id":s.id,"skill":s.skill,"status":s.status} for s in swaps])

@skills_bp.route("/get-matches", methods=["GET"])
@jwt_required()
def get_matches():
    uid = get_jwt()["sub"]
    matches = get_best_matches(uid, top_k=5)
    return jsonify(matches)
