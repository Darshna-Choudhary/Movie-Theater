import sys
import os

# allow access to Flask app package
sys.path.append(os.path.abspath("../flask_api"))

from fastapi import FastAPI
import socketio

from db import init_mongo
mongo = init_mongo()

# create socket server
sio = socketio.AsyncServer(
    async_mode="asgi",
    cors_allowed_origins="*"
)

app = FastAPI()
socket_app = socketio.ASGIApp(sio, app)

# IMPORTANT: load socket events AFTER sio exists
import socket_events