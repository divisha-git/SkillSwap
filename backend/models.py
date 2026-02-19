from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import Enum

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = "users"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False)
    experience_level = db.Column(db.String(80))
    availability = db.Column(db.String(120))
    rating = db.Column(db.Float, default=0.0)
    skills = db.relationship("Skill", backref="user", cascade="all, delete-orphan")

class Skill(db.Model):
    __tablename__ = "skills"
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    skill_name = db.Column(db.String(120), nullable=False)
    type = db.Column(db.String(20), nullable=False)

class MentorshipSession(db.Model):
    __tablename__ = "mentorship_sessions"
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    alumni_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    topic = db.Column(db.String(200), nullable=False)
    status = db.Column(db.String(20), default="pending")
    feedback = db.Column(db.Text)
    rating = db.Column(db.Float)

class SkillSwapRequest(db.Model):
    __tablename__ = "skillswap_requests"
    id = db.Column(db.Integer, primary_key=True)
    sender_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    receiver_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    skill = db.Column(db.String(120), nullable=False)
    status = db.Column(db.String(20), default="pending")
