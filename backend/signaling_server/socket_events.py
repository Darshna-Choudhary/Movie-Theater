from main import sio
from app.models.room_model import update_playback, get_room


# -----------------------------
# JOIN ROOM
# -----------------------------
@sio.event
async def join_room(sid, data):
    room_id = data.get("roomId")
    if not room_id:
        return

    await sio.enter_room(sid, room_id)

    # Sync playback state for late joiners
    room = get_room(room_id)
    if not room:
        return

    await sio.emit(
        "sync_video",
        {
            "action": "play" if room.get("isPlaying") else "pause",
            "time": room.get("currentTime", 0)
        },
        room=room_id
    )


# -----------------------------
# VIDEO EVENTS
# -----------------------------
@sio.event
async def video_event(sid, data):
    room_id = data.get("roomId")
    action = data.get("action")
    time = data.get("time")

    if not room_id or action not in ["play", "pause", "seek"]:
        return

    if action == "play":
        update_playback(room_id, True, time)
    elif action == "pause":
        update_playback(room_id, False, time)
    elif action == "seek":
        update_playback(room_id, None, time)

    await sio.emit(
        "sync_video",
        {
            "action": action,
            "time": time
        },
        room=room_id,
        skip_sid=sid
    )