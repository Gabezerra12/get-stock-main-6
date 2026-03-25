# 3️⃣ Rotas de autenticação

# 📄 src/routes/auth_routes.py

from flask import Blueprint
from src.Application.Controllers.auth_controller import AuthController

auth_routes = Blueprint("auth", __name__)

@auth_routes.route("/api/auth/login", methods=["POST"])
def login():
    return AuthController.login()


@auth_routes.route("/api/refresh", methods=["POST"])
def refresh():
    return AuthController.refresh()


# ⚠️ DEBUG ONLY - Recuperar código para teste local
@auth_routes.route("/api/debug/codigo/<email>", methods=["GET"])
def debug_get_code(email):
    from src.Infrastructure.Model.usuario_model import User
    from flask import jsonify
    user = User.query.filter_by(email=email).first()
    if not user:
        return jsonify({"error": "Usuário não encontrado"}), 404
    return jsonify({"email": email, "codigo": user.codigo, "status": user.status}), 200


