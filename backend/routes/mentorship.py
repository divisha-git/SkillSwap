from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt
from ..models import db, MentorshipSession

mentorship_bp = Blueprint("mentorship_bp", __name__)

@mentorship_bp.route("/request-mentorship", methods=["POST"])
@jwt_required()
def request_mentorship():
    data = request.get_json() or {}
    session = MentorshipSession(
        student_id=get_jwt()["sub"],
        alumni_id=int(data.get("alumni_id")),
        topic=data.get("topic",""),
        status="pending",
    )
    db.session.add(session)
    db.session.commit()
    return jsonify({"message": "mentorship requested"})

@mentorship_bp.route("/mentorship/update", methods=["POST"])
@jwt_required()
def update_mentorship():
    data = request.get_json() or {}
    s = MentorshipSession.query.get(int(data.get("id")))
    if not s:
        return jsonify({"error":"not found"}), 404
    s.status = data.get("status","pending")
    db.session.commit()
    return jsonify({"message":"updated"})

@mentorship_bp.route("/mentorship/sessions", methods=["GET"])
@jwt_required()
def list_sessions():
    uid = get_jwt()["sub"]
    sessions = MentorshipSession.query.filter((MentorshipSession.student_id==uid)|(MentorshipSession.alumni_id==uid)).all()
    return jsonify([{"id":s.id,"topic":s.topic,"status":s.status} for s in sessions])
