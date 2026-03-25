# 📄 Exemplo de Middleware de autenticação

# 📄 src/Infrastructure/Middleware/auth_middleware.py

from functools import wraps
from flask import request, jsonify, g
from src.Infrastructure.Security.jwt_handler import decode_token


def auth_required(f):

    @wraps(f)
    def decorated(*args, **kwargs):

        auth_header = request.headers.get("Authorization")

        if not auth_header:
            return jsonify({"error": "Token não enviado"}), 401

        try:
            token = auth_header.split(" ")[1]
            decoded = decode_token(token)
            g.user_id = decoded.get("user_id")
            g.is_admin = decoded.get("is_admin", False)

        except Exception as e:
            return jsonify({"error": "Token inválido", "detail": str(e)}), 401

        return f(*args, **kwargs)

    return decorated