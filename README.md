# 🎬 Movie Theatre

A real-time **watch-party web application** where two users can watch movies together with synchronized playback and live video/voice calling.

Built using **Flask**, **FastAPI (ASGI)**, **WebRTC**, **HLS streaming**, and **React**.

---

## ✨ Features

- 🔐 JWT Authentication (Login / Signup)
- 🎥 Upload MP4 videos and auto-convert to HLS streaming
- 👥 Private 2-person theatre rooms
- ▶️ Synchronized video playback (play / pause / seek sync)
- 📞 Real-time voice & video calling using WebRTC
- ⚡ ASGI WebSocket signaling server
- 📡 Low-latency streaming using HLS.js
- 🧠 MongoDB database integration

---

## 🏗️ Architecture

The application runs **two backend servers**:

| Service | Technology | Port | Purpose |
|---|---|---|---|
| Flask API | Flask | 5000 | Auth, rooms, uploads, HLS serving |
| Signaling Server | FastAPI + Socket.IO (ASGI) | 8000 | WebRTC + realtime sync |
| Frontend | React (Vite) | 5173 | User Interface |

MovieTheater/
│
├── backend/
│ ├── flask_api/
│ └── signaling_server/
│
└── frontend/

---

## 🧠 How It Works

1. User logs in and receives a JWT token.
2. Host creates a theatre room.
3. Video is uploaded and converted into **HLS (.m3u8 + .ts)** using FFmpeg.
4. Users join the same room.
5. WebSocket signaling synchronizes:
   - video playback
   - seeking
   - pause/play events
6. WebRTC establishes peer-to-peer audio/video call.

---

## ⚙️ Tech Stack

### Backend
- Flask
- FastAPI (ASGI)
- Python Socket.IO
- MongoDB
- JWT Authentication
- FFmpeg

### Frontend
- React
- React Router
- HLS.js
- WebRTC API
- Socket.IO Client

---

## 🚀 Local Setup

See full instructions here:

👉 **LOCAL_SETUP.md**

(Contains step-by-step setup for MongoDB, backend servers, and frontend.)

---

## 🔌 API Endpoints

### Authentication
POST /auth/register
POST /auth/login

### Rooms
POST /room/create
POST /room/join
GET /room/<roomCode>

### Video
POST /video/upload
GET /video/hls/<videoId>/stream.m3u8

---

## 🔄 WebSocket Events

| Event | Description |
|---|---|
| `join_room` | User joins theatre |
| `video_event` | Play/Pause/Seek sync |
| `offer` | WebRTC offer |
| `answer` | WebRTC answer |
| `ice_candidate` | ICE exchange |

---

## 📂 Video Storage

Uploads are stored locally:
backend/flask_api/uploads/
├── originals/
└── hls/

HLS segments are generated automatically after upload.

---

## 🛡️ Authentication

- JWT-based authentication
- Protected routes on frontend
- Authorization header required for API calls

---

## 📸 Demo Flow

1. Register / Login
2. Create Session
3. Upload Movie
4. Share Room Code
5. Watch together with live call 🎬❤️

---

## 👨‍💻 Author

Built as a full-stack real-time systems project demonstrating:

- distributed backend architecture
- realtime communication
- media streaming pipelines
- WebRTC signaling

---

## 📜 License

This project is for educational and portfolio purposes.
