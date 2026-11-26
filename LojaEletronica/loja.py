from .classes import ProdutoDigital, ProdutoFisico


def cadastrar_produto_fisico():
    """Coleta e cria um ProdutoFisico."""
    try:
        nome = input("Digite o nome do produto físico: ").strip()
        preco = float(input("Digite o preço do produto: ").replace(",", "."))
        peso = float(input("Digite o peso em kg: ").replace(",", "."))
        produto = ProdutoFisico(nome, preco, peso)
    except ValueError as erro:
        print(f"Erro ao cadastrar produto físico: {erro}")
        return None
    else:
        print(f"Cadastrado: {produto.exibir_detalhes()}")
        return produto
    finally:
        print("Finalizada a tentativa de cadastro físico.")


def cadastrar_produto_digital():
    """Coleta e cria um ProdutoDigital."""
    try:
        nome = input("Digite o nome do produto digital: ").strip()
        preco = float(input("Digite o preço do produto: ").replace(",", "."))
        tamanho_mb = float(
            input("Digite o tamanho do arquivo em MB: ").replace(",", ".")
        )
        produto = ProdutoDigital(nome, preco, tamanho_mb)
    except ValueError as erro:
        print(f"Erro ao cadastrar produto digital: {erro}")
        return None
    else:
        print(f"Cadastrado: {produto.exibir_detalhes()}")
        return produto
    finally:
        print("Finalizada a tentativa de cadastro digital.")


def buscar_produto(produtos, nome):
    """Retorna o índice do produto pelo nome ou lança IndexError."""
    for indice, produto in enumerate(produtos):
        if produto.get_nome().lower() == nome.strip().lower():
            return indice
    raise IndexError(f"Produto '{nome}' não foi encontrado.")


def calcular_media_precos(produtos):
    """Calcula a média dos preços ou lança ZeroDivisionError se a lista estiver vazia."""
    if not produtos:
        raise ZeroDivisionError("Nenhum produto cadastrado para calcular a média.")

    return sum(produto.get_preco() for produto in produtos) / len(produtos)


def exibir_relatorio(produtos):
    """Exibe quantidade, média, maior preço e menor preço."""
    if not produtos:
        raise IndexError("Nenhum produto cadastrado para gerar o relatório.")

    quantidade = len(produtos)
    precos = [produto.get_preco() for produto in produtos]
    media = calcular_media_precos(produtos)
    mais_caro = max(produtos, key=lambda produto: produto.get_preco())
    mais_barato = min(produtos, key=lambda produto: produto.get_preco())

    print("\n=== RELATÓRIO DA LOJA ===")
    print(f"Quantidade total: {quantidade}")
    print(f"Média dos preços: R$ {media:.2f}")
    print(f"Produto mais caro: {mais_caro.exibir_detalhes()}")
    print(f"Produto mais barato: {mais_barato.exibir_detalhes()}")


def executar_menu():
    """Executa o menu interativo da loja eletrônica."""
    produtos = []

    while True:
        print("\n=== LOJA ELETRÔNICA ===")
        print("1 - Cadastrar produto físico")
        print("2 - Cadastrar produto digital")
        print("3 - Listar todos os produtos")
        print("4 - Buscar produto pelo nome")
        print("5 - Calcular média dos preços")
        print("6 - Exibir relatório dos produtos")
        print("7 - Sair")

        try:
            opcao = int(input("Escolha uma opção: "))
        except ValueError:
            print("Entrada inválida! Digite apenas números de 1 a 7.")
            continue

        try:
            if opcao == 1:
                produto = cadastrar_produto_fisico()
                if produto is not None:
                    produtos.append(produto)

            elif opcao == 2:
                produto = cadastrar_produto_digital()
                if produto is not None:
                    produtos.append(produto)

            elif opcao == 3:
                if not produtos:
                    raise IndexError("Nenhum produto cadastrado no momento.")
                print("\nProdutos cadastrados:")
                for contador, produto in enumerate(produtos, start=1):
                    print(f"{contador}. {produto.exibir_detalhes()}")

            elif opcao == 4:
                nome = input("Digite o nome do produto para buscar: ").strip()
                indice = buscar_produto(produtos, nome)
                print(
                    f"Produto encontrado na posição {indice}: "
                    f"{produtos[indice].exibir_detalhes()}"
                )

            elif opcao == 5:
                media = calcular_media_precos(produtos)
                print(f"Média dos preços: R$ {media:.2f}")

            elif opcao == 6:
                exibir_relatorio(produtos)

            elif opcao == 7:
                print("Programa encerrado com segurança.")
                break

            else:
                print("Opção inválida! Escolha um número entre 1 e 7.")
        except (ValueError, ZeroDivisionError, IndexError) as erro:
            print(f"Operação não concluída: {erro}")
            print("Tente novamente com dados válidos.")
        else:
            if opcao != 7:
                print("Operação processada.")
        finally:
            print("Ciclo do menu finalizado.")
