from biblioteca import Biblioteca
from livro import Livro
from usuario import Usuario

biblioteca = Biblioteca()


def exibir_menu():
    print("\n========== Sistema de Biblioteca ==========")
    print("1 - Cadastrar Livro")
    print("2 - Cadastrar Usuario")
    print("3 - Consultar Livros")
    print("4 - Consultar Usuarios")
    print("5 - Registrar Emprestimo")
    print("6 - Registrar Devolucao")
    print("7 - Consultar Emprestimos")
    print("8 - Consultar Emprestimos Atrasados")
    print("9 - Consultar Disponibilidade")
    print("0 - Sair")


while True:
    exibir_menu()

    opcao = input("Escolha uma opção: ")

    if opcao == "0":
        print("Sistema encerrado.")
        break

    elif opcao == "1":
        while True:
            titulo = input("Digite o titulo: ").strip()

            if titulo:
                break
            else:
                print("ERRO: titulo e obrigatorio.")  

        while True:
             autor = input("Digite o autor: ").strip()

             if autor:
                 break
             else:
                 print("ERRO: o autor e obrigatorio.")


        while True:
            try:
                ano = int(input("Digite o ano de publicação: "))
                if ano > 0:
                    break
                else:
                    print("ERRO: o ano deve ser maior que zero.")
            except ValueError:
                print("ERRO: digite um ano valido.")

        while True:
            try:
                quantidade = int(input("Digite a quantidade: "))
                if quantidade >= 0:
                    break
                else:
                    print("ERRO: a quantidade nao pode ser negativa.")
            except ValueError:
                print("ERRO: digite uma quantidade valida.")

        livro_existente = None

        for livro in biblioteca.livros:
            if (livro.titulo.lower() == titulo.lower()
                    and livro.autor.lower() == autor.lower()
                    and livro.ano == ano):
                livro_existente = livro
                break

        if livro_existente:
            livro_existente.quantidade += quantidade
            print("Livro ja cadastrado. Quantidade atualizada!")
        else:
            livro = Livro(titulo, autor, ano, quantidade)
            biblioteca.cadastrar_livro(livro)
            print("Livro cadastrado com sucesso!")

    elif opcao == "2":
        while True:
            nome = input("Digite nome do usuario: ").strip()

            if nome:
                break
            else:
                print("Erro: o nome e obrigatorio.")

        while True:
            identificacao = input("Digite a identificação: ").strip()

            if not identificacao:
                print("ERRO: a identificação e obrigatoria.")
                continue

            identificacao_existente = False

            for usuario in biblioteca.usuarios:
                if usuario.identificacao == identificacao:
                    identificacao_existente = True
                    break

            if identificacao_existente:
                print("ERRO: essa identificação ja esta cadastrada.")
            else:
                break

        while True:
            contato = input("Digite o contato: ").strip()

            if contato:
                break
            else:
                print("Erro: o contato e obrigatorio.")

        usuario = Usuario(nome, identificacao, contato)
        biblioteca.cadastrar_usuario(usuario)

        print("Usuario cadastrado com sucesso!")
        print("Total de usuarios:", len(biblioteca.usuarios))

    elif opcao == "3":
        biblioteca.consultar_livros()

    elif opcao == "4":
        biblioteca.consultar_usuarios()

    elif opcao == "5":
        identificacao = input("Digite a identificação do Usuario: ")

        usuario_encontrado = None

        for usuario in biblioteca.usuarios:
            if usuario.identificacao == identificacao:
                usuario_encontrado = usuario
                break

        if usuario_encontrado is None:
            print("Usuario nao encontrado.")
        else:
            print("Usuario encontrado: ", usuario_encontrado.nome)
            titulo = input("Digite o titulo do livro: ")

            livro_encontrado = None

            for livro in biblioteca.livros:
                if livro.titulo.lower() == titulo.lower():
                    livro_encontrado = livro
                    break

            if livro_encontrado is None:
                print("Livro nao encontrado: ")
            else:
                print("Livro encontrado: ", livro_encontrado.titulo)
                biblioteca.registrar_emprestimo(
                    usuario_encontrado, livro_encontrado
                )

    elif opcao == "6":
        identificacao = input("Digite a identificação do usuario: ")

        emprestimo_encontrato = None

        for emprestimo in biblioteca.emprestimos:
            if emprestimo.usuario.identificacao == identificacao:
                if emprestimo.situacao == "Em aberto":
                    emprestimo_encontrato = emprestimo
                    break

        if emprestimo_encontrato is None:
            print("Nenhum emprestimo em aberto encontrado para este usuario.")
        else:
            print("Emprestimo encontrado:", emprestimo_encontrato.livro.titulo)
            biblioteca.registrar_devolucao(emprestimo_encontrato)

    elif opcao == "7":
        biblioteca.consultar_emprestimos()

    elif opcao == "8":
        biblioteca.consultar_emprestimos_atrasados()

    elif opcao == "9":
        biblioteca.consultar_disponibilidade_livros()

    else:
        print("Opção ainda não implementada.")