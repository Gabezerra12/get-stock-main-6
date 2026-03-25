# 3️⃣ Criar AuthService

# 📄 Application/Service/auth_service.py

from src.Infrastructure.Security.jwt_handler import (
    generate_access_token,
    generate_refresh_token,
    decode_token
)

class AuthService:

    @staticmethod
    def login(user):

        access_token = generate_access_token(user.id, user.is_admin)
        refresh_token = generate_refresh_token(user.id, user.is_admin)

        return {
            "access_token": access_token,
            "refresh_token": refresh_token
        }

    @staticmethod
    def refresh_token(refresh_token):

        decoded = decode_token(refresh_token)

        if decoded["type"] != "refresh":
            raise Exception("Token inválido")

        new_access = generate_access_token(decoded["user_id"], decoded.get("is_admin", False))

        return {
            "access_token": new_access
        }
    
    