estoque = []

# Função para cadastrar produto
def cadastrar_produto():
    print("\n=== Cadastro de Produto ===")
    
    codigo = input("Digite o código do produto: ")

    # Verificar se o código já existe
    for produto in estoque:
        if produto["codigo"] == codigo:
            print("Erro: Já existe um produto com esse código.")
            return

    nome = input("Digite o nome do produto: ")

    # Validação do preço
    try:
        preco = float(input("Digite o preço do produto: "))
        if preco < 0:
            print("Erro: O preço não pode ser negativo.")
            return
    except ValueError:
        print("Erro: Preço inválido.")
        return

    # Validação da quantidade
    try:
        quantidade = int(input("Digite a quantidade do produto: "))
        if quantidade < 0:
            print("Erro: A quantidade não pode ser negativa.")
            return
    except ValueError:
        print("Erro: Quantidade inválida.")
        return

    # Criando dicionário do produto
    produto = {
        "codigo": codigo,
        "nome": nome,
        "preco": preco,
        "quantidade": quantidade
    }

    # Adicionando à lista estoque
    estoque.append(produto)

    print("Produto cadastrado com sucesso!")

# Função para calcular total de produtos
def calcular_total_produtos():
    print("\n=== Total de Produtos em Estoque ===")
    
    total = 0
    for produto in estoque:
        total += produto["quantidade"]

    print(f"Quantidade total de produtos no estoque: {total}")

# Menu principal
def menu():
    while True:
        print("\n===== SISTEMA DE ESTOQUE =====")
        print("1 - Cadastrar Produto")
        print("2 - Calcular Total de Produtos em Estoque")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_produto()
        elif opcao == "2":
            calcular_total_produtos()
        elif opcao == "0":
            print("Encerrando o sistema...")
            break
        else:
            print("Opção inválida. Tente novamente.")

menu()