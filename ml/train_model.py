import os
import pickle
import numpy as np
from sqlalchemy import create_engine, text
from sklearn.linear_model import LogisticRegression

def _db_uri():
    return (
        f"mysql+pymysql://{os.getenv('MYSQL_USER','root')}:{os.getenv('MYSQL_PASSWORD','')}"
        f"@{os.getenv('MYSQL_HOST','localhost')}/{os.getenv('MYSQL_DB','skillswap')}"
    )

def build_dataset():
    engine = create_engine(_db_uri())
    with engine.connect() as conn:
        rows = conn.execute(text("SELECT student_id, alumni_id, status, rating FROM mentorship_sessions")).fetchall()
    X = []
    y = []
    for r in rows:
        label = 1 if (r[2] or "") in ("accepted","completed") else 0
        X.append([float(r[3] or 0.0)])
        y.append(label)
    if not X:
        X = [[0.0],[1.0],[2.5],[4.0],[5.0]]
        y = [0,0,1,1,1]
    return np.array(X), np.array(y)

def train_and_save(model_path="ml_model.pkl"):
    X, y = build_dataset()
    model = LogisticRegression()
    model.fit(X, y)
    with open(model_path, "wb") as f:
        pickle.dump(model, f)
    return model_path

if __name__ == "__main__":
    p = train_and_save()
    print({"model_path": p})
