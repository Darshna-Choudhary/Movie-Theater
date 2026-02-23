# 🎬 Couple Theatre — Local Setup Guide

This document explains **step-by-step** how to run the Couple Theatre project locally.

The project consists of **three parts**:

1. **Flask API Server** → Authentication, Rooms, Video Upload & HLS Streaming
2. **ASGI Signaling Server** → WebRTC + realtime sync (Socket.IO)
3. **React Frontend** → User interface

---

# 📁 Project Architecture

```
MovieTheater/
│
├── backend/
│   ├── flask_api/          # REST backend (Flask)
│   ├── signaling_server/   # WebRTC signaling (FastAPI + Socket.IO)
│   └── venv/
│
└── frontend/
```

---

# ✅ Prerequisites

Install these before running:

* Python **3.10+**
* Node.js **18+**
* MongoDB (local installation)
* FFmpeg installed & available in PATH

---

## Verify installations

```bash
python --version
node -v
mongod --version
ffmpeg -version
```

---

# 🧠 Important Concept

The backend runs **TWO SERVERS**:

| Server           | Port | Purpose                  |
| ---------------- | ---- | ------------------------ |
| Flask API        | 5000 | Auth, rooms, upload, HLS |
| Signaling Server | 8000 | WebRTC + video sync      |

Both must run simultaneously.

---

# ⚙️ Backend Setup

## 1️⃣ Go to backend folder

```bash
cd backend
```

---

## 2️⃣ Create Virtual Environment

```bash
python -m venv venv
```

Activate:

### Windows

```bash
venv\Scripts\activate
```

### Mac/Linux

```bash
source venv/bin/activate
```

You should see:

```
(venv)
```

---

## 3️⃣ Install Dependencies

Install Flask API requirements:

```bash
pip install -r flask_api/requirements.txt
```

Install signaling server requirements:

```bash
pip install -r signaling_server/requirements.txt
```

---

# 🔐 Environment Variables

Create file:

```
backend/flask_api/.env
```

Add:

```
SECRET_KEY=generate_random_string
JWT_SECRET_KEY=generate_random_string
MONGO_URI=mongodb://localhost:27017/couple_theatre
JWT_ACCESS_TOKEN_EXPIRES=3600
JWT_REFRESH_TOKEN_EXPIRES=86400
```

Generate keys using:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

---

# 🗄️ Start MongoDB

Run MongoDB locally:

```bash
mongod
```

Leave this running.

---

# 🚀 Run Backend Servers

You need **two terminals**.

---

## Terminal 1 — Flask API

```bash
cd backend/flask_api
python app.py
```

Expected output:

```
Running on http://127.0.0.1:5000
```

---

## Terminal 2 — Signaling Server

```bash
cd backend/signaling_server
uvicorn main:socket_app --host 0.0.0.0 --port 8000 --reload
```

Expected output:

```
Application startup complete.
```

---

# 📂 Upload Locations

Uploaded videos are stored in:

```
backend/flask_api/uploads/originals/
backend/flask_api/uploads/hls/
```

HLS segments (`.m3u8` + `.ts`) are generated automatically using FFmpeg.

---

# 💻 Frontend Setup

Open a new terminal:

```bash
cd frontend
npm install
npm run dev
```

Frontend runs at:

```
http://localhost:5173
```

---

# 🔌 Backend Endpoints

## Authentication

```
POST /auth/register
POST /auth/login
```

---

## Room Management

```
POST /room/create
POST /room/join
GET  /room/<roomCode>
```

---

## Video Streaming

```
POST /video/upload
GET  /video/hls/<videoId>/stream.m3u8
```

---

## WebSocket Server

```
ws://localhost:8000
```

Socket events:

* `join_room`
* `video_event`
* `offer`
* `answer`
* `ice_candidate`

---

# ✅ Correct Startup Order

1. MongoDB
2. Flask API (port 5000)
3. Signaling Server (port 8000)
4. Frontend

---

# 🧪 Quick Health Check

1. Register user
2. Login → receive JWT
3. Create session
4. Upload video
5. Open Theatre page
6. Video sync works between users

---

# ⚠️ Common Issues

## ❌ `uvicorn not recognized`

Activate virtual environment first.

```
venv\Scripts\activate
```

---

## ❌ WebSocket not connecting

Ensure frontend connects to:

```
http://localhost:8000
```

NOT port 5000.

---

## ❌ Mongo errors (`NoneType has no attribute rooms`)

Signaling server Mongo initialization missing. Restart both servers.

---

## ❌ Videos not appearing

Check:

```
backend/flask_api/uploads/
```

Uploads are relative to Flask working directory.

---

# 🧩 Development Notes

* Flask handles REST APIs only.
* FastAPI ASGI server handles realtime signaling.
* Video playback uses HLS.js.
* Calls use WebRTC peer connection.

---

# ✅ Project Ready

If all steps succeed, the Couple Theatre app runs locally with:

✔ JWT authentication
✔ Room-based watch parties
✔ Synchronized playback
✔ Peer-to-peer video calls

---
