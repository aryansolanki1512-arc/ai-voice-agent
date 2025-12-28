from fastapi import APIRouter
from app.db.database import get_db

router = APIRouter(prefix="/admin", tags=["Admin"])

@router.get("/appointments")
def get_appointments():
    db = get_db()
    rows = db.execute("""
        SELECT
            name,
            phone,
            date,
            time,
            created_at
        FROM appointments
        ORDER BY created_at DESC
    """).fetchall()
    db.close()

    return [dict(row) for row in rows]
