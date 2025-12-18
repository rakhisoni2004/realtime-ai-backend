from app.db import supabase
from datetime import datetime

def create_session(session_id: str):
    supabase.table("sessions").insert({
        "session_id": session_id,
        "start_time": datetime.utcnow().isoformat()
    }).execute()

def log_event(session_id: str, role: str, content: str):
    supabase.table("events").insert({
        "session_id": session_id,
        "role": role,
        "content": content
    }).execute()

def close_session(session_id: str, duration: int):
    supabase.table("sessions").update({
        "end_time": datetime.utcnow().isoformat(),
        "duration_seconds": duration
    }).eq("session_id", session_id).execute()
def get_conversation(session_id: str):
    res = (
        supabase
        .table("events")
        .select("role, content")
        .eq("session_id", session_id)
        .order("created_at")
        .execute()
    )
    return res.data
