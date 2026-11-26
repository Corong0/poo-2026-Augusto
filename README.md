# poo-2026-Augusto
Repositório de atividades e projetos da disciplina de Programação Orientada a Objetos (2º BTI).

# Loja Eletronica POO

Sistema de gerenciamento de uma loja eletronica desenvolvido em Python para o projeto final de Programacao Orientada a Objetos do Colegio UNASP.

## Objetivo

Cadastrar produtos fisicos e digitais, listar registros, buscar pelo nome, calcular a media dos preços e gerar um relatório pelo terminal.

## Funcionalidades

- Cadastro de produtos fisicos com nome, preço e peso.
- Cadastro de produtos digitais com nome, preço e tamanho em MB.
- Lista heterogenea com polimorfismo.
- Busca pelo nome.
- Média, maior preço e menor preço.
- Relatório com quantidade total e produtos extremos.
- Validação de entradas e continuidade do menu após erros.

## Tecnologias

- Python 3
- Biblioteca padrão `unittest`
- Terminal

## Estrutura

```text
LojaEletronica/
├── classes/
│   ├── __init__.py
│   ├── produto.py
│   ├── produto_fisico.py
│   └── produto_digital.py
├── loja.py
└── __init__.py
docs/
├── diagrama_uml.png
└── relatorio_tecnico.md
tests/
└── test_loja.py
main.py
Avaliações/Avaliação_final_4ºbim.py
```

## Arquitetura

`Produto` concentra nome e preço. `ProdutoFisico` adiciona peso e `ProdutoDigital` adiciona tamanho de arquivo. As subclasses usam `super().__init__()` e sobrescrevem `exibir_detalhes()`. Os objetos ficam na mesma lista e executam o metodo correspondente sem verificações de tipo.

## Instalacao

Requer Python 3 instalado.

```powershell
python --version
```

## Execucao

Na raiz do projeto:

```powershell
python main.py
```

Também é possível executar o arquivo da avaliação:

```powershell
python ".\Avaliações\Avaliação_final_4ºbim.py"
```

## Testes

Na raiz do projeto:

```powershell
python -m unittest discover -s tests -v
```

## Integrantes do grupo

- Nome: [PENDENTE]
- Nome: [PENDENTE]
- Nome: [PENDENTE]
