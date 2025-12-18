from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from app.state import sessions
from app.llm import stream_reply
from app.repo import (
    create_session,
    log_event,
    close_session,
    get_conversation
)
from app.summary import generate_summary
import time

router = APIRouter()

@router.websocket("/ws/session/{session_id}")
async def websocket_endpoint(websocket: WebSocket, session_id: str):
    await websocket.accept()

    start_time = time.time()

    if session_id not in sessions:
        sessions[session_id] = []
        create_session(session_id)

    await websocket.send_text("CONNECTED FROM SERVER")
    log_event(session_id, "system", "session_connected")

    try:
        while True:
            user_msg = await websocket.receive_text()

            # save user message
            sessions[session_id].append({"role": "user", "content": user_msg})
            log_event(session_id, "user", user_msg)

            # stream AI reply
            ai_chunks = []
            async for chunk in stream_reply(user_msg):
                ai_chunks.append(chunk)
                await websocket.send_text(chunk)

            ai_full = "".join(ai_chunks)
            sessions[session_id].append({"role": "ai", "content": ai_full})
            log_event(session_id, "ai", ai_full)

    except WebSocketDisconnect:
        # 🔥 STEP 6.3 STARTS HERE
        duration = int(time.time() - start_time)

        events = get_conversation(session_id)
        summary = generate_summary(events)

        close_session(
            session_id=session_id,
            duration=duration,
            summary=summary
        )

        print(f"Session closed: {session_id}")
