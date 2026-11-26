# Relatorio Tecnico do Projeto Final

## 1. Identificacao

- Nome do projeto: Loja Eletronica POO
- Dominio: gerenciamento terminal de produtos eletronicos
- Integrantes: Augusto Coelho, Pedro Coelho
- Turma: 2ºBTI
- Data de entrega: 27/11/26
- Repositorio GitHub: https://github.com/Corong0/poo-2026-Augusto.git

## 2. Escopo e levantamento de requisitos

O sistema resolve o cadastro e a consulta de produtos fisicos e digitais em memoria. Os requisitos funcionais incluem cadastro, listagem, busca, media e relatório. Os requisitos nao funcionais incluem Python legivel, execucao pelo terminal, encapsulamento e modularizacao.

Prioridade alta: cadastro valido, heranca, polimorfismo e robustez. Prioridade media: relatório e documentacao.

## 3. Mapeamento de entidades para objetos

`Produto` representa dados comuns. `ProdutoFisico` representa peso. `ProdutoDigital` representa tamanho de arquivo em MB. `loja.py` coordena o menu e a colecao em memoria.

## 4. Modelagem UML

O diagrama está em `docs/diagrama_uml.png`. As duas subclasses herdam de `Produto`. Não existe relacionamento persistente além da loja armazenar uma lista de referencias a objetos `Produto`.

## 5. Abstração e encapsulamento

Nome, preço, peso e tamanho estão privados com dois underscores. Getters e setters validam os dados antes da alteração. A lógica protege as regras mesmo fora do menu.

## 6. Heranca e polimorfismo

As subclasses chamam `super().__init__(nome, preco)`. Cada uma sobrescreve `exibir_detalhes()`. A lista aceita objetos diferentes e chama o mesmo metodo sem `isinstance()` ou condicionais de tipo.

## 7. Robustez e excecoes

- `ValueError`: opções nao numericas e dados invalidos.
- `ZeroDivisionError`: media ou relatório sem registros.
- `IndexError`: busca ou consulta quando nao existem registros.

Os blocos de cadastro usam `try`, `except`, `else` e `finally`. O menu usa `except` especifico e `else` para sucesso. `finally` executa o fechamento logico de cada ciclo ou tentativa.

## 8. Menu interativo

O menu possui sete opções e permanece em `while True` até a opção 7.

## 9. Testes e depuração

Testes em `tests/test_loja.py` cobrem cadastro valido e invalido, getters/setters, heranca, sobrescrita, polimorfismo, colecoes, busca inexistente e entradas invalidas. Resultado executado: **13 testes passaram em 0.002 segundo**. O teste de entrada no menu foi simulado com `abc` seguido da opção de saída.

## 10. Versionamento e colaboracao

- Repositorio: https://github.com/Corong0/poo-2026-Augusto.git
- Numero de commits: 4
- Divisão de tarefas: Não determinado
- Bibliotecas: apenas biblioteca padrao Python.

## 11. Etica, segurança e direito digital

O sistema trabalha apenas com dados informados pelo usuario em memoria, sem banco ou transmissão externa. Não inclui licenças ou materiais externos além do codigo produzido pelo grupo. **[PENDENTE - revisar politicas de publicação]**

## 12. Integracao fé e ensino

A organizaçao em superclasse e subclasses evidencia ordem e interdependencia: responsabilidades comuns ficam centralizadas e comportamentos especializados preservam o todo. O projeto pode servir a comunidade escolar como exemplo de organização, respeito aos dados e responsabilidade tecnologica.

## 13. Preparacao para a defesa

Demonstracao sugerida:

1. Executar o menu.
2. Cadastrar um produto fisico.
3. Cadastrar um produto digital.
4. Percorrer a lista polimorfica.
5. Buscar, calcular media e exibir relatório.
6. Demonstrar entrada invalida e lista vazia.

Responsaveis por apresentação: Augusto e Pedro

## 14. Autoavaliacao

- Modelagem UML e encapsulamento: evidencias no diagrama e nos atributos privados.
- Heranca e polimorfismo: evidencias nas subclasses e na lista heterogenea.
- Robustez: evidencias nos blocos de excecoes.
- Menu: evidencias em `LojaEletronica/loja.py`.
- Testes: evidencias em `tests/test_loja.py`.
- GitHub e defesa: **[PENDENTE - completar com dados verificados do grupo]**

## 15. Como Rodar e Testar

- python main.py
- python -m unittest discover -s tests -v