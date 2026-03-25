# 📦 Controller Produto
# Controller adaptado para Flask
# 📄 src/Application/controllers/produto_controller.py



from flask import request, jsonify, g
from src.Application.Service.produto_service import ProdutoService


class ProdutoController:

    @staticmethod
    def create_produto():
        try:
            data = request.get_json()
            if not data:
                return jsonify({"error": "JSON inválido"}), 400

            nome = data.get("nome")
            preco = data.get("preco")
            quantidade = data.get("quantidade")
            status = data.get("status", "ATIVO")
            imagem = data.get("imagem")

            produto = ProdutoService.create_produto(
                user_id=g.user_id,
                nome=nome,
                preco=preco,
                quantidade=quantidade,
                status=status,
                imagem=imagem
            )

            return jsonify({
                "message": "Produto criado com sucesso",
                "product": produto.to_dict()
            }), 201

        except Exception as e:
            return jsonify({"error": str(e)}), 400

    @staticmethod
    def list_produtos():
        try:
            produtos = ProdutoService.list_produtos(g.user_id)
            return jsonify({"produtos": [p.to_dict() for p in produtos]}), 200

        except Exception as e:
            return jsonify({"error": str(e)}), 400

    @staticmethod
    def produto_detail(id):
        produto = ProdutoService.get_produto(g.user_id, id)
        if not produto:
            return jsonify({"error": "Produto não encontrado"}), 404

        return jsonify({"produto": produto.to_dict()}), 200

    @staticmethod
    def update_produto(id):
        try:
            data = request.get_json()
            if not data:
                return jsonify({"error": "JSON inválido"}), 400

            nome = data.get("nome")
            preco = data.get("preco")
            quantidade = data.get("quantidade")
            status = data.get("status")
            imagem = data.get("imagem")

            produto = ProdutoService.update_produto(
                g.user_id,
                id,
                nome=nome,
                preco=preco,
                quantidade=quantidade,
                status=status,
                imagem=imagem
            )

            if not produto:
                return jsonify({"error": "Produto não encontrado"}), 404

            return jsonify({"message": "Produto atualizado", "product": produto.to_dict()}), 200

        except Exception as e:
            return jsonify({"error": str(e)}), 400

    @staticmethod
    def disable_produto(id):
        produto = ProdutoService.disable_produto(g.user_id, id)
        if not produto:
            return jsonify({"error": "Produto não encontrado"}), 404

        return jsonify({"message": "Produto inativado", "product": produto.to_dict()}), 200
        
