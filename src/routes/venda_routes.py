# 📄 src/routes/sale_routes.py

from flask import Blueprint
from src.Application.Controllers.venda_controller import VendaController
from src.Infrastructure.Middleware.auth_middleware import auth_required


venda_routes = Blueprint("vendas", __name__)


# =========================
# CRIAR VENDA
# =========================
@venda_routes.route("/api/sales", methods=["POST"])
@venda_routes.route("/api/vendas", methods=["POST"])
@auth_required
def create_venda():
    return VendaController.create_venda()


# =========================
# LISTAR VENDAS
# =========================
@venda_routes.route("/api/sales", methods=["GET"])
@venda_routes.route("/api/vendas", methods=["GET"])
@auth_required
def list_vendas():
    return VendaController.list_vendas()


# =========================
# DETALHE DA VENDA
# =========================
@venda_routes.route("/api/sales/<int:id>", methods=["GET"])
@venda_routes.route("/api/vendas/<int:id>", methods=["GET"])
@auth_required
def venda_detail(id):
    return VendaController.venda_detail(id)


# =========================
# CANCELAR VENDA
# =========================
@venda_routes.route("/api/sales/<int:id>/cancel", methods=["PATCH"])
@venda_routes.route("/api/vendas/<int:id>/cancelar", methods=["PATCH"])
@auth_required
def cancel_venda(id):
    return VendaController.cancel_venda(id)
