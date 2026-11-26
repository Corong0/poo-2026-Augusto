import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from LojaEletronica.classes import Produto, ProdutoDigital, ProdutoFisico
from LojaEletronica.loja import (
    buscar_produto,
    calcular_media_precos,
    executar_menu,
    exibir_relatorio,
)


class TestProduto(unittest.TestCase):
    def test_cadastro_produto_valido(self):
        produto = Produto("Monitor", 450)
        self.assertEqual(produto.get_nome(), "Monitor")
        self.assertEqual(produto.get_preco(), 450.0)

    def test_produto_invalido(self):
        with self.assertRaises(ValueError):
            Produto("AB", 450)
        with self.assertRaises(ValueError):
            Produto("Monitor", 0)

    def test_getters_setters(self):
        produto = Produto("Monitor", 450)
        produto.set_nome("Teclado")
        produto.set_preco(120)
        self.assertEqual(produto.get_nome(), "Teclado")
        self.assertEqual(produto.get_preco(), 120.0)
        with self.assertRaises(ValueError):
            produto.set_nome("A")
        with self.assertRaises(ValueError):
            produto.set_preco(-1)


class TestHerancaPolimorfismo(unittest.TestCase):
    def test_subclasses_e_super(self):
        fisico = ProdutoFisico("Notebook", 3000, 1.8)
        digital = ProdutoDigital("Curso", 200, 850)
        self.assertIsInstance(fisico, Produto)
        self.assertIsInstance(digital, Produto)
        self.assertEqual(fisico.get_nome(), "Notebook")
        self.assertEqual(digital.get_nome(), "Curso")

    def test_sobrescrita_e_lista_heterogenea(self):
        produtos = [
            ProdutoFisico("Notebook", 3000, 1.8),
            ProdutoDigital("Curso", 200, 850),
        ]
        detalhes = [produto.exibir_detalhes() for produto in produtos]
        self.assertIn("Produto físico", detalhes[0])
        self.assertIn("Produto digital", detalhes[1])

    def test_validacoes_subclasses(self):
        with self.assertRaises(ValueError):
            ProdutoFisico("Notebook", 3000, 0)
        with self.assertRaises(ValueError):
            ProdutoDigital("Curso", 200, -1)


class TestColecoes(unittest.TestCase):
    def setUp(self):
        self.produtos = [
            ProdutoFisico("Notebook", 3000, 1.8),
            ProdutoDigital("Curso", 200, 850),
            ProdutoFisico("Mouse", 100, 0.2),
        ]

    def test_media(self):
        self.assertAlmostEqual(calcular_media_precos(self.produtos), 1100.0)

    def test_maior_menor(self):
        mais_caro = max(self.produtos, key=lambda produto: produto.get_preco())
        mais_barato = min(self.produtos, key=lambda produto: produto.get_preco())
        self.assertEqual(mais_caro.get_nome(), "Notebook")
        self.assertEqual(mais_barato.get_nome(), "Mouse")

    def test_lista_vazia(self):
        with self.assertRaises(ZeroDivisionError):
            calcular_media_precos([])

    def test_busca_inexistente(self):
        with self.assertRaises(IndexError):
            buscar_produto(self.produtos, "Monitor")


class TestMenu(unittest.TestCase):
    def test_entrada_invalida_no_menu(self):
        saida = io.StringIO()
        with patch("builtins.input", side_effect=["abc", "7"]):
            with redirect_stdout(saida):
                executar_menu()
        self.assertIn("Entrada inválida", saida.getvalue())

    def test_menu_sem_produtos(self):
        saida = io.StringIO()
        with patch("builtins.input", side_effect=["3", "7"]):
            with redirect_stdout(saida):
                executar_menu()
        self.assertIn("Nenhum produto cadastrado", saida.getvalue())

    def test_relatorio_vazio(self):
        with self.assertRaises(IndexError):
            exibir_relatorio([])


if __name__ == "__main__":
    unittest.main()
