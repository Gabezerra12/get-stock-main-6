# 💰 Controller Venda
# src/Application/controllers/venda_controller.py

# 📄 src/Application/controllers/venda_controller.py
from flask import request, jsonify, g
from src.Application.Service.venda_service import VendaService


class VendaController:

    @staticmethod
    def create_venda():
        try:
            data = request.get_json()
            if not data:
                return jsonify({"error": "JSON inválido"}), 400

            produto_id = data.get("produtoId") or data.get("product_id") or data.get("produto_id")
            quantidade = data.get("quantidade") or data.get("quantity")

            if produto_id is None or quantidade is None:
                return jsonify({"error": "produtoId e quantidade são obrigatórios"}), 400

            venda = VendaService.create_venda(g.user_id, produto_id, quantidade)

            return jsonify({"message": "Venda criada com sucesso", "sale": venda.to_dict()}), 201

        except Exception as e:
            return jsonify({"error": str(e)}), 400

    @staticmethod
    def list_vendas():
        try:
            vendas = VendaService.list_vendas(g.user_id)
            return jsonify({"vendas": [v.to_dict() for v in vendas]}), 200

        except Exception as e:
            return jsonify({"error": str(e)}), 400

    @staticmethod
    def venda_detail(id):
        venda = VendaService.venda_detail(g.user_id, id)
        if not venda:
            return jsonify({"error": "Venda não encontrada"}), 404

        return jsonify({"sale": venda.to_dict()}), 200

    @staticmethod
    def cancel_venda(id):
        result = VendaService.cancel_venda(g.user_id, id)

        if not result:
            return jsonify({"error": "Venda não encontrada"}), 404

        return jsonify({"message": "Venda cancelada com sucesso"}), 200
