# 👤 Controller Usuário
# src/Application/controllers/usuario_controller.py

"""
from flask import request, jsonify, make_response
from src.Application.Service.usuario_service import UserService


class UserController:

    @staticmethod
    def register_user():

        data = request.get_json()

        name = data.get("name")
        cnpj = data.get("cnpj")
        email = data.get("email")
        celular = data.get("celular")
        password = data.get("password")

        # validação básica
        if not name or not email or not password or not celular:
            return make_response(
                jsonify({"erro": "Campos obrigatórios não informados"}),
                400
            )

        user = UserService.create_user(
            name=name,
            cnpj=cnpj,
            email=email,
            celular=celular,
            password=password,
            status="INATIVO"
        )

        return make_response(
            jsonify({
                "mensagem": "Usuário criado. Código enviado via WhatsApp.",
                "usuario": user.to_dict()
            }),
            201
        )
    

        @staticmethod
        def list_users():
            users = UserService.get_all_users()

            return make_response(
                jsonify([user.to_dict() for user in users]),
                200
            )

    @staticmethod
    def activate_user():

        data = request.get_json()

        celular = data.get("celular")
        codigo = data.get("codigo")

        if not celular or not codigo:
            return make_response(
                jsonify({"erro": "Celular e código são obrigatórios"}),
                400
            )

        result = UserService.activate_user(celular, codigo)

        if result is None:
            return make_response(
                jsonify({"erro": "Usuário não encontrado"}),
                404
            )

        if result is False:
            return make_response(
                jsonify({"erro": "Código inválido"}),
                400
            )

        return make_response(
            jsonify({
                "mensagem": "Usuário ativado com sucesso"
            }),
            200
        )


#=================================================

from flask import request, jsonify, make_response
from src.Application.Service.usuario_service import UserService

class UserController:

    @staticmethod
    def register_user():
        data = request.get_json()

        name = data.get("name")
        cnpj = data.get("cnpj")
        email = data.get("email")
        celular = data.get("celular")
        password = data.get("password")

        if not name or not email or not password or not celular:
            return make_response(
                jsonify({"erro": "Campos obrigatórios não informados"}),
                400
            )

        user = UserService.create_user(
            name=name,
            cnpj=cnpj,
            email=email,
            celular=celular,
            password=password,
            status="INATIVO"
        )

        return make_response(
            jsonify({
                "mensagem": "Usuário criado. Código enviado via WhatsApp.",
                "usuario": user.to_dict()
            }),
            201
        )

    # ✅ AGORA FORA DO MÉTODO
    @staticmethod
    def list_users():
        users = UserService.get_all_users()

        return make_response(
            jsonify([user.to_dict() for user in users]),
            200
        )

    @staticmethod
    def activate_user():
        data = request.get_json()

        celular = data.get("celular")
        codigo = data.get("codigo")

        if not celular or not codigo:
            return make_response(
                jsonify({"erro": "Celular e código são obrigatórios"}),
                400
            )

        result = UserService.activate_user(celular, codigo)

        if result is None:
            return make_response(
                jsonify({"erro": "Usuário não encontrado"}),
                404
            )

        if result is False:
            return make_response(
                jsonify({"erro": "Código inválido"}),
                400
            )

        return make_response(
            jsonify({
                "mensagem": "Usuário ativado com sucesso"
            }),
            200
        )

"""




from flask import request, jsonify, make_response
from src.Application.Service.usuario_service import UserService


class UserController:

    # ✅ CRIAR USUÁRIO
    @staticmethod
    def register_user():
        data = request.get_json()

        if not data:
            return make_response(
                jsonify({"erro": "JSON inválido"}),
                400
            )

        name = data.get("name")
        cnpj = data.get("cnpj")
        email = data.get("email")
        celular = data.get("celular")
        password = data.get("password")
        is_admin = bool(data.get("is_admin", False))

        if not name or not email or not password or not celular:
            return make_response(
                jsonify({"erro": "Campos obrigatórios não informados"}),
                400
            )

        user = UserService.create_user(
            name=name,
            cnpj=cnpj,
            email=email,
            celular=celular,
            password=password,
            status="INATIVO",
            is_admin=is_admin
        )

        # Recupera o código para debug (apenas dev)
        from src.Infrastructure.Model.usuario_model import User
        user_obj = User.query.filter_by(email=email).first()
        codigo = user_obj.codigo if user_obj else None

        return make_response(
            jsonify({
                "mensagem": "Usuário criado. Código enviado via WhatsApp.",
                "usuario": user.to_dict(),
                "_debug_codigo_para_ativacao": codigo
            }),
            201
        )

    # ✅ LISTAR TODOS
    @staticmethod
    def list_users():
        users = UserService.get_all_users()

        return make_response(
            jsonify([user.to_dict() for user in users]),
            200
        )

    # ✅ BUSCAR POR ID
    @staticmethod
    def get_user(user_id):
        user = UserService.get_user_by_id(user_id)

        if not user:
            return make_response(
                jsonify({"erro": "Usuário não encontrado"}),
                404
            )

        return make_response(
            jsonify(user.to_dict()),
            200
        )

    # ✅ ATUALIZAR
    @staticmethod
    def update_user(user_id):
        data = request.get_json()

        if not data:
            return make_response(
                jsonify({"erro": "JSON inválido"}),
                400
            )

        user = UserService.update_user(user_id, data)

        if not user:
            return make_response(
                jsonify({"erro": "Usuário não encontrado"}),
                404
            )

        return make_response(
            jsonify({
                "mensagem": "Usuário atualizado",
                "usuario": user.to_dict()
            }),
            200
        )

    # ✅ DELETAR
    @staticmethod
    def delete_user(user_id):
        result = UserService.delete_user(user_id)

        if not result:
            return make_response(
                jsonify({"erro": "Usuário não encontrado"}),
                404
            )

        return make_response(
            jsonify({"mensagem": "Usuário deletado"}),
            200
        )

    # ✅ ATIVAR USUÁRIO
    @staticmethod
    def activate_user():
        data = request.get_json()

        if not data:
            return make_response(
                jsonify({"erro": "JSON inválido"}),
                400
            )

        celular = data.get("celular")
        codigo = data.get("codigo")

        if not celular or not codigo:
            return make_response(
                jsonify({"erro": "Celular e código são obrigatórios"}),
                400
            )

        result = UserService.activate_user(celular, codigo)

        if result is None:
            return make_response(
                jsonify({"erro": "Usuário não encontrado"}),
                404
            )

        if result is False:
            return make_response(
                jsonify({"erro": "Código inválido"}),
                400
            )

        return make_response(
            jsonify({"mensagem": "Usuário ativado com sucesso"}),
            200
        )