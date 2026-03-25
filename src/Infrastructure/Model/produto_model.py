# 📦 Model Produto
# src/infrastructue/models/produto_model.py

from src.config.data_base import db
from datetime import datetime


class Produto(db.Model):

    __tablename__ = "produtos"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    nome = db.Column(db.String(200), nullable=False)
    preco = db.Column(db.Float, nullable=False)
    quantidade = db.Column(db.Integer, default=0)
    status = db.Column(db.String(20), default="ATIVO")
    imagem = db.Column(db.String(500))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # RELACIONAMENTO
    vendas = db.relationship("Venda", backref="produto", lazy=True)

    def to_dict(self):
        return {
            "id": self.id,
            "nome": self.nome,
            "preco": self.preco,
            "quantidade": self.quantidade,
            "status": self.status,
            "imagem": self.imagem
        }