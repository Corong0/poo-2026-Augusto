class Produto:
    """Superclasse que representa os dados comuns de um produto."""

    def __init__(self, nome, preco):
        self.__nome = ""
        self.__preco = 0.0
        self.set_nome(nome)
        self.set_preco(preco)

    def get_nome(self):
        return self.__nome

    def get_preco(self):
        return self.__preco

    def set_nome(self, nome):
        if not isinstance(nome, str) or len(nome.strip()) < 3:
            raise ValueError(
                "Nome inválido! O nome deve ter pelo menos 3 caracteres."
            )
        self.__nome = nome.strip()

    def set_preco(self, preco):
        if (
            isinstance(preco, bool)
            or not isinstance(preco, (int, float))
            or preco <= 0
        ):
            raise ValueError("Preço inválido! O preço deve ser maior que zero.")
        self.__preco = float(preco)

    def exibir_detalhes(self):
        return f"{self.__nome} | R$ {self.__preco:.2f}"
