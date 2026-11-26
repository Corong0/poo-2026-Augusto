from .produto import Produto


class ProdutoDigital(Produto):
    """Representa um produto digital que possui tamanho de arquivo em MB."""

    def __init__(self, nome, preco, tamanho_mb):
        super().__init__(nome, preco)
        self.__tamanho_mb = 0.0
        self.set_tamanho_mb(tamanho_mb)

    def get_tamanho_mb(self):
        return self.__tamanho_mb

    def set_tamanho_mb(self, tamanho_mb):
        if (
            isinstance(tamanho_mb, bool)
            or not isinstance(tamanho_mb, (int, float))
            or tamanho_mb <= 0
        ):
            raise ValueError(
                "Tamanho inválido! O tamanho do arquivo deve ser maior que zero."
            )
        self.__tamanho_mb = float(tamanho_mb)
    def exibir_detalhes(self):
        return (
            f"Produto digital: {super().exibir_detalhes()} "
            f"| Arquivo: {self.__tamanho_mb:.2f} MB"
        )
