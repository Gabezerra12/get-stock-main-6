# 👤 Service Usuário
# src/Application/Service/usuario_service.py

"""
import bcrypt
import random

from src.Domain.user import UserDomain
from src.Infrastructure.Model.usuario_model import User
from src.config.data_base import db
from src.Infrastructure.ExternalServices.twilio_service import TwilioService


class UserService:

    @staticmethod
    def create_user(name, cnpj, email, celular, password, status="INATIVO"):

        # 1️⃣ Criptografa senha
        password_hash = bcrypt.hashpw(
            password.encode("utf-8"),
            bcrypt.gensalt()
        ).decode("utf-8")

        # 2️⃣ Gera código
        codigo = str(random.randint(1000, 9999))

        # 3️⃣ Salva usuário
        user = User(
            name=name,
            cnpj=cnpj,
            email=email,
            celular=celular,
            password=password_hash,
            codigo=codigo,
            status=status
        )

        db.session.add(user)
        db.session.commit()

        # 4️⃣ Envia WhatsApp
        try:
            TwilioService().send_whatsapp(
                celular,
                f"Olá {name}, seu código de ativação é: {codigo}"
            )
        except Exception as e:
            print(f"[UserService] Erro ao enviar WhatsApp: {e}")

        # 5️⃣ Retorna Domain
        return UserDomain(
            id=user.id,
            name=user.name,
            email=user.email,
            celular=user.celular,
            password_hash=user.password,
            status=user.status
        )

    @staticmethod
    def activate_user(celular, codigo):

        user = User.query.filter_by(celular=celular).first()

        if not user:
            return None

        if user.codigo != codigo:
            return False

        user.status = "ATIVO"
        db.session.commit()

        return True
    
"""

import bcrypt
import random

from src.Domain.user import UserDomain
from src.Infrastructure.Model.usuario_model import User
from src.config.data_base import db
from src.Infrastructure.ExternalServices.twilio_service import TwilioService


class UserService:

    # 🔁 helper (boa prática)
    @staticmethod
    def _to_domain(user):
        return UserDomain(
            id=user.id,
            name=user.name,
            email=user.email,
            celular=user.celular,
            password_hash=user.password,
            status=user.status,
            is_admin=user.is_admin
        )

    @staticmethod
    def create_user(name, cnpj, email, celular, password, status="INATIVO", is_admin=False):

        if User.query.filter((User.email == email) | (User.cnpj == cnpj)).first():
            raise ValueError("Usuário com e-mail ou CNPJ já existe")

        password_hash = bcrypt.hashpw(
            password.encode("utf-8"),
            bcrypt.gensalt()
        ).decode("utf-8")

        codigo = str(random.randint(1000, 9999))

        user = User(
            name=name,
            cnpj=cnpj,
            email=email,
            celular=celular,
            password=password_hash,
            codigo=codigo,
            status=status,
            is_admin=is_admin
        )

        db.session.add(user)
        db.session.commit()

        try:
            TwilioService().send_whatsapp(
                celular,
                f"Olá {name}, seu código de ativação é: {codigo}"
            )
        except Exception as e:
            print(f"[UserService] Erro ao enviar WhatsApp: {e}")

        return UserService._to_domain(user)

    # ✅ LISTAR TODOS
    @staticmethod
    def get_all_users():
        users = User.query.all()
        return [UserService._to_domain(user) for user in users]

    # ✅ BUSCAR POR ID
    @staticmethod
    def get_user_by_id(user_id):
        user = User.query.get(user_id)

        if not user:
            return None

        return UserService._to_domain(user)

    # ✅ BUSCAR POR EMAIL
    @staticmethod
    def get_user_by_email(email):
        user = User.query.filter_by(email=email).first()

        if not user:
            return None

        return UserService._to_domain(user)

    # ✅ AUTENTICAR
    @staticmethod
    def authenticate_user(email, password):
        user = User.query.filter_by(email=email).first()

        if not user:
            return None

        if user.status != "ATIVO":
            return None

        if not bcrypt.checkpw(password.encode("utf-8"), user.password.encode("utf-8")):
            return None

        return UserService._to_domain(user)

    # ✅ ATUALIZAR
    @staticmethod
    def update_user(user_id, data):
        user = User.query.get(user_id)

        if not user:
            return None

        user.name = data.get("name", user.name)
        user.email = data.get("email", user.email)
        user.celular = data.get("celular", user.celular)

        db.session.commit()

        return UserService._to_domain(user)

    # ✅ DELETAR
    @staticmethod
    def delete_user(user_id):
        user = User.query.get(user_id)

        if not user:
            return None

        db.session.delete(user)
        db.session.commit()

        return True

    # ✅ ATIVAR
    @staticmethod
    def activate_user(celular, codigo):

        user = User.query.filter_by(celular=celular).first()

        if not user:
            return None

        if user.codigo != codigo:
            return False

        user.status = "ATIVO"
        user.codigo = None

        db.session.commit()

        return True