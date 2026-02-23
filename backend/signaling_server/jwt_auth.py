from jose import jwt
import os

SECRET = os.getenv("JWT_SECRET_KEY")

def verify_token(token):
    try:
        return jwt.decode(token, SECRET, algorithms=["HS256"])
    except:
        return None