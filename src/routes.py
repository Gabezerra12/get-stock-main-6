
# # 📄 src/routes.py

# # from Application.Controllers.usuario_controller import UserController
# # from flask import jsonify, make_response

# # def init_routes(app):    
# #     @app.route('/api', methods=['GET'])
# #     def health():
# #         return make_response(jsonify({
# #             "mensagem": "API - OK; Docker - Up",
# #         }), 200)
    
# #     @app.route('/user', methods=['POST'])
# #     def register_user():
# #         return UserController.register_user()
    

# # ====================== ACIMA ORIGINAL  =========================================================

# # 📄 src/routes.py
# from flask import jsonify, make_response

# from src.Application.Controllers.usuario_controller import UserController
# from src.Application.Controllers.produto_controller import ProdutoController
# from src.Application.Controllers.auth_controller import AuthController

# from src.Infrastructure.Middleware.auth_middleware import auth_required


# def init_routes(app):

#     @app.route('/api', methods=['GET'])
#     def health():
#         return make_response(jsonify({
#             "mensagem": "API - OK; Docker - Up"
#         }), 200)


#     # =========================
#     # USUÁRIOS
#     # =========================

#     @app.route('/api/usuario', methods=['GET'])
#     def list_users():
#         return UserController.list_users()


#     @app.route('/api/usuario', methods=['POST'])
#     def register_user():
#         return UserController.register_user()


#     # =========================
#     # AUTH
#     # =========================

#     @app.route("/api/refresh", methods=["POST"])
#     def refresh():
#         return AuthController.refresh()


#     # =========================
#     # PRODUTOS
#     # =========================

#     @app.route("/api/produtos", methods=["GET"])
#     @auth_required
#     def list_products():
#         return ProdutoController.list_products()


#     @app.route("/api/produtos", methods=["POST"])
#     @auth_required
#     def create_product():
#         return ProdutoController.create_product()


#     @app.route("/api/produtos/<int:id>", methods=["GET"])
#     @auth_required
#     def product_detail(id):
#         return ProdutoController.product_detail(id)


#     @app.route("/api/produtos/<int:id>", methods=["PUT"])
#     @auth_required
#     def update_product(id):
#         return ProdutoController.update_product(id)


#     @app.route("/api/produtos/<int:id>/inativado", methods=["PATCH"])
#     @auth_required
#     def disable_product(id):
#         return ProdutoController.disable_product(id)




#  ==================== Usando rotas BruePrint ================================


from flask import jsonify, make_response

# from src.routes.user_routes import user_routes
# from src.routes.product_routes import product_routes
# from src.routes.auth_routes import auth_routes

from src.routes import user_routes
from src.routes import produto_routes
from src.routes import auth_routes
from src.routes import venda_routes


def init_routes(app):

    @app.route("/api", methods=["GET"])
    def health():
        return make_response(jsonify({
            "mensagem": "API - OK; Docker - Up"
        }), 200)

    # registrar blueprints
    app.register_blueprint(user_routes)
    app.register_blueprint(produto_routes)
    app.register_blueprint(auth_routes)
    app.register_blueprint(venda_routes)