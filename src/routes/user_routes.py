# 1️⃣ Rotas de usuários

# 📄 src/routes/user_routes.py
"""
from flask import Blueprint
from src.Application.Controllers.usuario_controller import UserController

user_routes = Blueprint("users", __name__)

@user_routes.route("/api/usuario", methods=["POST"])
def register_user():
    return UserController.register_user()


@user_routes.route("/api/usuario", methods=["GET"])
def list_users():
    return UserController.list_users()

@user_routes.route("/api/usuario/<int: user_id>", methods=["GET"])
def list_user(user_id):
    return UserController.list_users()


@user_routes.route("/api/usuario/ativado", methods=["POST"])
def activate_user():
    return UserController.activate_user()

"""


from flask import Blueprint
from src.Application.Controllers.usuario_controller import UserController

user_routes = Blueprint("users", __name__)

# ✅ Criar usuário
@user_routes.route("/api/usuario", methods=["POST"])
@user_routes.route("/api/sellers", methods=["POST"])
def register_user():
    return UserController.register_user()

# ✅ Listar todos
@user_routes.route("/api/usuario", methods=["GET"])
@user_routes.route("/api/sellers", methods=["GET"])
def list_users():
    return UserController.list_users()

# ✅ Buscar por ID
@user_routes.route("/api/usuario/<int:user_id>", methods=["GET"])
@user_routes.route("/api/sellers/<int:user_id>", methods=["GET"])
def get_user(user_id):
    return UserController.get_user(user_id)

# ✅ Ativar usuário
@user_routes.route("/api/usuario/ativado", methods=["POST"])
@user_routes.route("/api/sellers/activate", methods=["POST"])
def activate_user():
    return UserController.activate_user()