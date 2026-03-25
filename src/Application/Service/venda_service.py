# 💰 Venda Service
# src/Application/Service/venda_service.py

from src.Infrastructure.Model.produto_model import Produto
from src.Infrastructure.Model.vendas_model import Venda
from src.Infrastructure.Model.usuario_model import User
from src.config.data_base import db


class VendaService:

    @staticmethod
    def create_venda(user_id, produto_id, quantidade):
        user = User.query.get(user_id)
        if not user or user.status != "ATIVO":
            raise ValueError("Seller inativo ou não encontrado")

        produto = Produto.query.filter_by(id=produto_id, user_id=user_id).first()

        if not produto:
            raise ValueError("Produto não encontrado")

        if produto.status != "ATIVO":
            raise ValueError("Produto inativo não pode ser vendido")

        if quantidade <= 0:
            raise ValueError("Quantidade deve ser maior que zero")

        if produto.quantidade < quantidade:
            raise ValueError("Estoque insuficiente")

        produto.quantidade -= quantidade

        venda = Venda(
            produto_id=produto_id,
            user_id=user_id,
            quantidade=quantidade,
            preco_venda=produto.preco
        )

        db.session.add(venda)
        db.session.commit()

        return venda

    @staticmethod
    def list_vendas(user_id):
        return Venda.query.filter_by(user_id=user_id).all()

    @staticmethod
    def venda_detail(user_id, venda_id):
        venda = Venda.query.filter_by(id=venda_id, user_id=user_id).first()
        return venda

    @staticmethod
    def cancel_venda(user_id, venda_id):
        venda = Venda.query.filter_by(id=venda_id, user_id=user_id).first()
        if not venda:
            return None

        produto = Produto.query.get(venda.produto_id)
        if produto:
            produto.quantidade += venda.quantidade

        db.session.delete(venda)
        db.session.commit()

        return True