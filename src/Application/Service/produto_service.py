# 📦 Produto Service
# src/Application/Service/produto_service.py

from src.Infrastructure.Model.produto_model import Produto
from src.config.data_base import db


class ProdutoService:

    @staticmethod
    def create_produto(user_id, nome, preco, quantidade, status="ATIVO", imagem=None):

        if not nome or preco is None or quantidade is None:
            raise ValueError("nome, preco e quantidade são obrigatórios")

        produto = Produto(
            user_id=user_id,
            nome=nome,
            preco=preco,
            quantidade=quantidade,
            status=status,
            imagem=imagem
        )

        db.session.add(produto)
        db.session.commit()

        return produto

    @staticmethod
    def list_produtos(user_id):
        return Produto.query.filter_by(user_id=user_id).all()

    @staticmethod
    def get_produto(user_id, produto_id):
        produto = Produto.query.filter_by(id=produto_id, user_id=user_id).first()
        if not produto:
            return None
        return produto

    @staticmethod
    def update_produto(user_id, produto_id, nome=None, preco=None, quantidade=None, status=None, imagem=None):
        produto = Produto.query.filter_by(id=produto_id, user_id=user_id).first()
        if not produto:
            return None

        if nome is not None:
            produto.nome = nome
        if preco is not None:
            produto.preco = preco
        if quantidade is not None:
            produto.quantidade = quantidade
        if status is not None:
            produto.status = status
        if imagem is not None:
            produto.imagem = imagem

        db.session.commit()

        return produto

    @staticmethod
    def disable_produto(user_id, produto_id):
        produto = Produto.query.filter_by(id=produto_id, user_id=user_id).first()
        if not produto:
            return None

        produto.status = "INATIVO"
        db.session.commit()
        return produto
