from src.routes.user_routes import user_routes
from src.routes.produto_routes import produto_routes
from src.routes.venda_routes import venda_routes
from src.routes.auth_routes import auth_routes

from flask import jsonify, make_response


def init_routes(app):

    app.register_blueprint(user_routes)
    app.register_blueprint(produto_routes)
    app.register_blueprint(venda_routes)
    app.register_blueprint(auth_routes)