import os
import math
import numpy as np
from sqlalchemy import create_engine, text

def _db_uri():
    return (
        f"mysql+pymysql://{os.getenv('MYSQL_USER','root')}:{os.getenv('MYSQL_PASSWORD','')}"
        f"@{os.getenv('MYSQL_HOST','localhost')}/{os.getenv('MYSQL_DB','skillswap')}"
    )

def _fetch_user_skills(engine, uid):
    with engine.connect() as conn:
        rows = conn.execute(text("SELECT skill_name, type FROM skills WHERE user_id=:uid"), {"uid": uid}).fetchall()
    offered = {r[0].lower() for r in rows if r[1]=="offered"}
    wanted = {r[0].lower() for r in rows if r[1]=="wanted"}
    return offered, wanted

def _fetch_alumni(engine):
    with engine.connect() as conn:
        rows = conn.execute(text("SELECT id, experience_level, availability, rating FROM users WHERE role='alumni'")).fetchall()
    return [{"id":r[0], "experience_level":r[1] or "", "availability":r[2] or "", "rating":float(r[3] or 0.0)} for r in rows]

def _skill_cosine(a_set, b_set):
    vocab = list(a_set | b_set)
    if not vocab: return 0.0
    a = np.array([1 if s in a_set else 0 for s in vocab])
    b = np.array([1 if s in b_set else 0 for s in vocab])
    num = float(np.dot(a,b))
    den = float(np.linalg.norm(a)*np.linalg.norm(b))
    return 0.0 if den==0 else num/den

def _availability_overlap(a, b):
    if not a or not b: return 0.0
    a_tokens = {t.strip().lower() for t in a.split(',')}
    b_tokens = {t.strip().lower() for t in b.split(',')}
    inter = len(a_tokens & b_tokens)
    union = len(a_tokens | b_tokens)
    return 0.0 if union==0 else inter/union

def _experience_gap(student_exp, alumni_exp):
    levels = ["intern","junior","mid","senior","lead"]
    def idx(x): 
        x = (x or "").strip().lower()
        return levels.index(x) if x in levels else 2
    gap = abs(idx(student_exp) - idx(alumni_exp))
    return 1.0 - min(gap,4)/4.0

def get_best_matches(user_id, top_k=5):
    engine = create_engine(_db_uri())
    student_offered, student_wanted = _fetch_user_skills(engine, user_id)
    with engine.connect() as conn:
        row = conn.execute(text("SELECT experience_level, availability, rating FROM users WHERE id=:id"), {"id": user_id}).fetchone()
        student_exp = (row[0] or "")
        student_avail = (row[1] or "")
        past_success = 0.0
        s_count = conn.execute(text("SELECT COUNT(*) FROM mentorship_sessions WHERE student_id=:id"), {"id": user_id}).scalar() or 0
        s_success = conn.execute(text("SELECT COUNT(*) FROM mentorship_sessions WHERE student_id=:id AND status='completed'"), {"id": user_id}).scalar() or 0
        past_success = 0.0 if s_count==0 else float(s_success)/float(s_count)
    alumni = _fetch_alumni(engine)
    scored = []
    for a in alumni:
        a_offered, a_wanted = _fetch_user_skills(engine, a["id"])
        sim = _skill_cosine(student_wanted, a_offered)
        avail = _availability_overlap(student_avail, a.get("availability",""))
        exp = _experience_gap(student_exp, a.get("experience_level",""))
        rating = a.get("rating",0.0)/5.0
        score = (0.4*sim + 0.2*avail + 0.2*exp + 0.1*past_success + 0.1*rating)
        scored.append({"alumni_id": a["id"], "compatibility": int(round(score*100))})
    scored.sort(key=lambda x: x["compatibility"], reverse=True)
    return scored[:top_k]
