# 2️⃣ Criar o gerador de tokens

# 📄 Infrastructure/Security/jwt_handler.py

import os
import jwt
from datetime import datetime, timedelta

SECRET_KEY = os.getenv("SECRET_KEY", "123456789")


def generate_access_token(user_id, is_admin=False):

    payload = {
        "user_id": user_id,
        "is_admin": is_admin,
        "exp": datetime.utcnow() + timedelta(minutes=30),
        "type": "access"
    }

    return jwt.encode(payload, SECRET_KEY, algorithm="HS256")


def generate_refresh_token(user_id, is_admin=False):

    payload = {
        "user_id": user_id,
        "is_admin": is_admin,
        "exp": datetime.utcnow() + timedelta(days=7),
        "type": "refresh"
    }

    return jwt.encode(payload, SECRET_KEY, algorithm="HS256")


def decode_token(token):
    return jwt.decode(token, SECRET_KEY, algorithms=["HS256"])