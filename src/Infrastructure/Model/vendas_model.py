# 💰 Model Venda
# src/infrastructue/models/vendas_model.py

from src.config.data_base import db
from datetime import datetime


class Venda(db.Model):

    __tablename__ = "vendas"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    produto_id = db.Column(db.Integer, db.ForeignKey("produtos.id"), nullable=False)
    quantidade = db.Column(db.Integer, nullable=False)
    preco_venda = db.Column(db.Float, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            "id": self.id,
            "user_id": self.user_id,
            "produto_id": self.produto_id,
            "quantidade": self.quantidade,
            "preco_venda": self.preco_venda
        }