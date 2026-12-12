from datetime import date, timedelta
from livro import Livro
from usuario import Usuario
from emprestimo import Emprestimo

class Biblioteca:
    def __init__(self):
        self.livros = []
        self.usuarios = []
        self.emprestimos = []

    def cadastrar_livro(self, livro):
        self.livros.append(livro)

    def cadastrar_usuario(self, usuario):
        self.usuarios.append(usuario)    

    def registrar_emprestimo(self, usuario, livro):
        if usuario not in self.usuarios:
            print("Usuario nao cadastrado.")
            return
        if livro not in self.livros:
            print("Livro nao cadastrado.")
            return
        if livro.emprestar():
            emprestimo = Emprestimo(usuario, livro, "Em aberto")
            self.emprestimos.append(emprestimo)
            print("Emprestimo registrado com sucesso!")
        else:
            print("Livro Indisponivel.")    
 
    def consultar_livros(self):
        if not self.livros:
            print("Nenhum livro cadastrado.")
            return

        for livro in self.livros:
            print("Titulo:", livro.titulo)
            print("Autor:", livro.autor)
            print("Quantidade:", livro.quantidade)
            print("-----------------------------")

    def consultar_usuarios(self):
        if not self.usuarios:
            print("Nenhum usuario cadastrado.")
            return
        for usuario in self.usuarios:
            print("Nome:", usuario.nome)
            print("Identificação:", usuario.identificacao)
            print("Contato:", usuario.contato)
            print("------------------------------")

    def consultar_emprestimos(self):
        if not self.emprestimos:
            print("Nenhum emprestimo registrado.")
            return
        for emprestimo in self.emprestimos:
            print("Usuario:", emprestimo.usuario.nome)
            print("Livro:", emprestimo.livro.titulo)
            print("Situação:", emprestimo.situacao)
            print("Data do emprestimo:", emprestimo.data_emprestimo)
            print("Data devolução:", emprestimo.data_devolucao_prevista)
            print("--------------------------------") 

    def consultar_emprestimos_usuario(self, identificacao):
        encontrou = False

        for emprestimo in self.emprestimos:
            if emprestimo.usuario.identificacao == identificacao:
                print("Usuario:", emprestimo.usuario.nome)
                print("Livro:", emprestimo.livro.titulo)
                print("Situação:", emprestimo.situacao)
                print("Data do emprestimo:", emprestimo.data_emprestimo)
                print("Data devolução:", emprestimo.data_devolucao_prevista)
                print("--------------------------------")         

                encontrou = True

        if not encontrou:
                print("nenhum emprestimo encontrado para este usuario.")     

    def consultar_emprestimos_atrasados(self):
        encontrou = False

        for emprestimo in self.emprestimos:
            if emprestimo.situacao == "Em aberto" and emprestimo.verificar_atraso():
                print("Usuario:", emprestimo.usuario.nome)
                print("Livro:", emprestimo.livro.titulo)
                print("Data prevista:", emprestimo.data_devolucao_prevista)
                print("Statua: ATRASADO")
                print("--------------------------------------")

                encontrou = True
        if not encontrou:
            print("Nenhum emprestimo em atraso.")       

    def consultar_disponibilidade_livros(self):
        if not self.livros:
            print("Nenhum livro cadastrado.")
            return

        for livro in self.livros:
                if livro.quantidade > 0:
                    print("Disponivel:", livro.titulo)
                    print("Exemplares:", livro.quantidade)
                else:
                    print("Indisponivel:", livro.titulo)
                    print("Exemplares:", livro.quantidade)

                print("----------------------------------")    
                    
if __name__ == "_main_":

    livro1 = Livro("Dom Casmurro", "Machado de Assis", 1899,3)
    usuario1 = Usuario("Ana Silva", "003","anasilva@gmail.com")

    biblioteca = Biblioteca()

    biblioteca.cadastrar_livro(livro1)
    biblioteca.cadastrar_usuario(usuario1)



    print("Livro cadastrado:", biblioteca.livros[0].titulo)
    print("Autor:", biblioteca.livros[0].autor)
    print("Quantidade:", biblioteca.livros[0].quantidade)

    print("Usuario cadastrado:", biblioteca.usuarios[0].nome)
    print("Identificação:", biblioteca.usuarios[0].identificacao)

    biblioteca.registrar_emprestimo(usuario1, livro1)

    print("Quantidade disponivel:", livro1.quantidade)
    print("Total de emprestimos:", len(biblioteca.emprestimos))

    emprestimo1 = biblioteca.emprestimos[0]
    biblioteca.registrar_devolucao(emprestimo1)

    print("Quantidade disponivel:", livro1.quantidade)
    print("Situação:", emprestimo1.situacao)

    biblioteca.registrar_devolucao(emprestimo1)
    print("Quantidade disponivel:", livro1.quantidade)

    print("\nConsulta de livros")
    biblioteca.consultar_livros()

    print("\nConsulta de usuarios")
    biblioteca.consultar_usuarios()

    print("\nConsulta de emprestimos")
    biblioteca.consultar_emprestimos()

    print("\nEmprestimo da usuaria 003")
    biblioteca.consultar_emprestimos_usuario("003")

    print("\nEmprestimo da usuaria 999")
    biblioteca.consultar_emprestimos_usuario("999")

    print("\nTeste de emprestimo atrasado")
    emprestimo1.data_devolucao_prevista = date.today() - timedelta(days=1)
    emprestimo1.situacao = "Em aberto"
    biblioteca.consultar_emprestimos_atrasados()

    emprestimo1.situacao = "Devolvido"
    emprestimo1.data_devolucao_prevista = date.today() + timedelta(days=7)

    print("\nVerificação apos restauração")
    print("Situação:", emprestimo1.situacao)
    print("Data prevista:", emprestimo1.data_devolucao_prevista)
    print("Quantidade disponivel:", emprestimo1.livro.quantidade)

    print("\nRelatorio de disponibilidade")
    biblioteca.consultar_disponibilidade_livros()

    print("\nTeste de livro indisponivel")
    livro1.quantidade = 0
    biblioteca.consultar_disponibilidade_livros()

    livro1.quantidade = 3
    print("\nQuantidade restaurada")
    print("Exemplares disponiveis:", livro1.quantidade)

