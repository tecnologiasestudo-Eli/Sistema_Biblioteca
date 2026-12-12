from datetime import date, timedelta

from livro import Livro
from usuario import Usuario


class Emprestimo:
    def __init__(self, usuario, livro, situacao):
        self.usuario = usuario
        self.livro = livro
        self.situacao = situacao


        self.data_emprestimo = date.today()
        self.data_devolucao_prevista = self.data_emprestimo + timedelta(days=7)

    def verificar_atraso(self):
         return date.today() > self.data_devolucao_prevista    

#usuario1 = Usuario("Ana Silva", "003","anasilva@gmail.com")
#livro1 = Livro("Dom Casmurro", "Machado de Assis", 1899, 3 )

#emprestimo1 = Emprestimo(usuario1, livro1, "Em aberto")

#print("Usuario:", emprestimo1.usuario.nome)
#print("Livro:", emprestimo1.livro.titulo)
#print("Situacao", emprestimo1.situacao)
#print("Data dos emprestimo:", emprestimo1.data_emprestimo)
#print("Devolver ate:", emprestimo1.data_devolucao_prevista)

   
#print("Em atraso", emprestimo1.verificar_atraso())

