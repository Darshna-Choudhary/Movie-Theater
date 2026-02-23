from flask import Flask
from flask_cors import CORS

from app.extensions.jwt import init_jwt
from app.extensions.db import init_db
from config import Config

from app.routes.auth_routes import auth_bp
from app.routes.protected_routes import protected_bp
from app.routes.room_routes import room_bp
from app.routes.video_routes import video_bp


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    CORS(app)

    init_db(app)
    init_jwt(app)

    app.register_blueprint(auth_bp)
    app.register_blueprint(protected_bp)
    app.register_blueprint(room_bp)
    app.register_blueprint(video_bp)

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)