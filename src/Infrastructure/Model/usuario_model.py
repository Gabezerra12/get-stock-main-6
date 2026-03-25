# 👤 Model Usuário
# src/infrastructue/models/user_model.py

from src.config.data_base import db
from datetime import datetime


class User(db.Model):

    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    cnpj = db.Column(db.String(20), unique=True, nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    celular = db.Column(db.String(20))
    password = db.Column(db.String(255), nullable=False)
    codigo = db.Column(db.String(4))
    status = db.Column(db.String(20), default="INATIVO")
    is_admin = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # RELACIONAMENTOS
    produtos = db.relationship("Produto", backref="user", lazy=True)
    vendas = db.relationship("Venda", backref="user", lazy=True)
    tokens = db.relationship("RefreshToken", backref="user", lazy=True)

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "cnpj": self.cnpj,
            "email": self.email,
            "celular": self.celular,
            "status": self.status,
            "is_admin": self.is_admin
        }