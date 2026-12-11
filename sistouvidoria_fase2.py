
import mysql.connector

conexao = mysql.connector.connect(
    host="localhost",
    user="root",
    password="admin",
    database="ouvidoria"
)

cursor = conexao.cursor()

while True:
    print("\n===== SISTEMA DE OUVIDORIA =====")
    print("1 - Listar reclamacoes")
    print("2 - Adicionar reclamacao")
    print("3 - Pesquisar reclamacao")
    print("4 - Remover reclamacao")
    print("5 - Quantidade de reclamacoes")
    print("6 - Substituir reclamacao")
    print("7 - Sair")
    print("8 - Ver ultima reclamacao")
    print("9 - Apagar todas as reclamacoes")

    opcao = input("\nDigite sua opcao: ")

    if opcao == "1":
        cursor.execute("SELECT * FROM reclamacoes")
        reclamacoes = cursor.fetchall()

        if len(reclamacoes) == 0:
            print("Nao existem reclamacoes cadastradas")
        else:
            for reclamacao in reclamacoes:
                print(reclamacao)

    elif opcao == "2":
        descricao = input("Digite sua reclamacao: ")

        cursor.execute(
            "INSERT INTO reclamacoes (descricao) VALUES (%s)",
            (descricao,)
        )

        conexao.commit()
        print("Reclamacao cadastrada com sucesso")

    elif opcao == "3":
        pesquisa = input("Digite uma palavra para pesquisar: ")

        cursor.execute(
            "SELECT * FROM reclamacoes WHERE descricao LIKE %s",
            ("%" + pesquisa + "%",)
        )

        reclamacoes = cursor.fetchall()

        if len(reclamacoes) == 0:
            print("Nenhuma reclamacao encontrada")
        else:
            for reclamacao in reclamacoes:
                print(reclamacao)

    elif opcao == "4":
        cursor.execute("SELECT * FROM reclamacoes")
        reclamacoes = cursor.fetchall()

        if len(reclamacoes) == 0:
            print("Nao existem reclamacoes para remover")
        else:
            for reclamacao in reclamacoes:
                print(reclamacao)

            numero = input("Digite o ID da reclamacao: ")

            cursor.execute(
                "DELETE FROM reclamacoes WHERE id = %s",
                (numero,)
            )

            conexao.commit()

            if cursor.rowcount > 0:
                print("Reclamacao removida com sucesso")
            else:
                print("ID nao encontrado")

    elif opcao == "5":
        cursor.execute("SELECT COUNT(*) FROM reclamacoes")
        total = cursor.fetchone()[0]

        print("Quantidade de reclamacoes:", total)

    elif opcao == "6":
        cursor.execute("SELECT * FROM reclamacoes")
        reclamacoes = cursor.fetchall()

        if len(reclamacoes) == 0:
            print("Nao existem reclamacoes para substituir")
        else:
            for reclamacao in reclamacoes:
                print(reclamacao)

            numero = input("Digite o ID da reclamacao: ")
            nova = input("Digite a nova reclamacao: ")

            cursor.execute(
                "UPDATE reclamacoes SET descricao = %s WHERE id = %s",
                (nova, numero)
            )

            conexao.commit()

            if cursor.rowcount > 0:
                print("Reclamacao substituida com sucesso")
            else:
                print("ID nao encontrado")

    elif opcao == "7":
        print("Obrigado por utilizar o sistema de ouvidoria")
        break

    elif opcao == "8":
        cursor.execute(
            "SELECT * FROM reclamacoes ORDER BY id DESC LIMIT 1"
        )

        reclamacao = cursor.fetchone()

        if reclamacao is None:
            print("Nao existem reclamacoes cadastradas")
        else:
            print("Ultima reclamacao cadastrada:")
            print(reclamacao)

    elif opcao == "9":
        confirmar = input(
            "Deseja apagar todas as reclamacoes? (s/n): "
        )

        if confirmar == "s":
            cursor.execute("DELETE FROM reclamacoes")
            conexao.commit()
            print("Todas as reclamacoes foram apagadas")
        else:
            print("Operacao cancelada")

    else:
        print("Opcao invalida")

cursor.close()
conexao.close()
