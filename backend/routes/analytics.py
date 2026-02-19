from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required
from sqlalchemy import func
from ..models import db, Skill, MentorshipSession

analytics_bp = Blueprint("analytics_bp", __name__)

@analytics_bp.route("/analytics", methods=["GET"])
@jwt_required()
def analytics():
    demand = db.session.query(Skill.skill_name, func.count(Skill.id)).filter(Skill.type=="wanted").group_by(Skill.skill_name).order_by(func.count(Skill.id).desc()).limit(10).all()
    active = db.session.query(MentorshipSession.alumni_id, func.count(MentorshipSession.id)).group_by(MentorshipSession.alumni_id).order_by(func.count(MentorshipSession.id).desc()).limit(10).all()
    total_sessions = db.session.query(func.count(MentorshipSession.id)).scalar() or 0
    success_sessions = db.session.query(func.count(MentorshipSession.id)).filter(MentorshipSession.status=="accepted").scalar() or 0
    ratio = 0 if total_sessions==0 else round(success_sessions*100/total_sessions, 2)
    return jsonify({
        "most_demanded_skills": [{"skill": s, "count": int(c)} for s,c in demand],
        "active_alumni": [{"alumni_id": int(a), "sessions": int(c)} for a,c in active],
        "success_ratio": ratio
    })
