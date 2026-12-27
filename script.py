import os

import psycopg2

# A senha do banco fica fora do código, em variável de ambiente.
# Antes de rodar, defina a variável SENHA_BANCO_DADOS no seu computador.
senha_banco = os.environ.get("SENHA_BANCO_DADOS")

if not senha_banco:
    print("Defina a variável de ambiente SENHA_BANCO_DADOS antes de rodar.")
else:
    # Tenta conectar ao banco de dados
    try:
        conexao = psycopg2.connect(
            host="localhost",
            database="postgres",
            user="postgres",
            password=senha_banco,
        )

        # Cria um 'cursor' para executar os comandos SQL
        cursor = conexao.cursor()

        print("Conexão com o banco de dados realizada com sucesso!")

        # Vamos buscar aquele Teclado Mecânico que você cadastrou?
        cursor.execute("SELECT nome, preco_revenda FROM Produtos;")
        produtos = cursor.fetchall()

        print("\n--- Produtos no Estoque ---")
        for produto in produtos:
            nome_produto = produto[0]
            preco = produto[1]
            print(f"Produto: {nome_produto} | Preço de Revenda: R$ {preco}")

        # Fecha a conexão para não consumir memória
        cursor.close()
        conexao.close()

    except Exception as erro:
        print(f"Erro ao conectar com o banco de dados: {erro}")
