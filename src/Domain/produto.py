
# 🧩 Domain de Produto (exemplo)

# 📄 src/Domain/produto.py


class ProductDomain:

    def __init__(self, nome, preco, quantidade, status="ATIVO"):
        self.nome = nome
        self.preco = preco
        self.quantidade = quantidade
        self.status = status

    def decrease_stock(self, amount):
        if amount > self.quantidade:
            raise ValueError("Estoque insuficiente")

        self.quantidade -= amount

        