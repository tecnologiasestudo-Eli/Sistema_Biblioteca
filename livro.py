class Livro:
    def __init__(self, titulo, autor, ano, quantidade):
        self.titulo = titulo
        self.autor = autor
        self.ano = ano
        self.quantidade = quantidade

    def consultar_disponibilidade(self):
        return self.quantidade > 0

    def emprestar(self):
        if self.consultar_disponibilidade():
            self.quantidade -=1
            return True
        else:
            return False
    def devolver(self):
        self.quantidade += 1
        return True
    





