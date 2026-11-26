from .produto import Produto


class ProdutoFisico(Produto):
    """Representa um produto físico que possui peso em quilogramas."""

    def __init__(self, nome, preco, peso):
        super().__init__(nome, preco)
        self.__peso = 0.0
        self.set_peso(peso)

    def get_peso(self):
        return self.__peso

    def set_peso(self, peso):
        if (
            isinstance(peso, bool)
            or not isinstance(peso, (int, float))
            or peso <= 0
        ):
            raise ValueError("Peso inválido! O peso deve ser maior que zero.")
        self.__peso = float(peso)

    def exibir_detalhes(self):
        return (
            f"Produto físico: {super().exibir_detalhes()} "
            f"| Peso: {self.__peso:.2f} kg"
        )
