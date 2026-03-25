# 4️⃣ Criar AuthController
# 📄 src/Application/Controllers/auth_controller.py

from flask import request, jsonify
from src.Application.Service.auth_service import AuthService
from src.Application.Service.usuario_service import UserService

class AuthController:

    @staticmethod
    def login():
        data = request.get_json()

        if not data:
            return jsonify({"error": "JSON inválido"}), 400

        email = data.get("email")
        password = data.get("senha") or data.get("password")

        if not email or not password:
            return jsonify({"error": "email e senha são obrigatórios"}), 400

        user = UserService.authenticate_user(email, password)

        if not user:
            return jsonify({"error": "Credenciais inválidas ou usuário inativo"}), 401

        tokens = AuthService.login(user)

        return jsonify(tokens), 200

    @staticmethod
    def refresh():

        refresh_token = request.json.get("refresh_token")

        tokens = AuthService.refresh_token(refresh_token)

        return jsonify(tokens)