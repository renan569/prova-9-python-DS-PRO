class Livro:
    def __init__(self, titulo, autor, id_livro):
        self.titulo = titulo
        self.autor = autor
        self.id_livro = id_livro
        self.disponivel = True  # status de empréstimo

    def __str__(self):
        status = "Disponível" if self.disponivel else "Emprestado"
        return f"[{self.id_livro}] {self.titulo} - {self.autor} ({status})"


class Membro:
    def __init__(self, nome, numero_membro):
        self.nome = nome
        self.numero_membro = numero_membro
        self.historico = []  # livros já emprestados

    def __str__(self):
        return f"Membro: {self.nome} (ID: {self.numero_membro})"


class Biblioteca:
    def __init__(self, nome):
        self.nome = nome
        self.catalogo = []  # lista de livros
        self.membros = []   # lista de membros

    # Adicionar livros e membros
    def adicionar_livro(self, titulo, autor, id_livro):
        livro = Livro(titulo, autor, id_livro)
        self.catalogo.append(livro)

    def adicionar_membro(self, nome, numero_membro):
        membro = Membro(nome, numero_membro)
        self.membros.append(membro)

    # Buscar livros
    def buscar_livro_por_titulo(self, titulo):
        return [livro for livro in self.catalogo if titulo.lower() in livro.titulo.lower()]

    def buscar_livro_por_autor(self, autor):
        return [livro for livro in self.catalogo if autor.lower() in livro.autor.lower()]

    def buscar_livro_por_id(self, id_livro):
        for livro in self.catalogo:
            if livro.id_livro == id_livro:
                return livro
        return None

    # Empréstimo de livros
    def emprestar_livro(self, id_livro, numero_membro):
        livro = self.buscar_livro_por_id(id_livro)
        membro = next((m for m in self.membros if m.numero_membro == numero_membro), None)

        if livro and membro:
            if livro.disponivel:
                livro.disponivel = False
                membro.historico.append(livro)
                print(f"O livro '{livro.titulo}' foi emprestado para {membro.nome}.")
            else:
                print("Este livro já está emprestado.")
        else:
            print("Livro ou membro não encontrado.")

    # Devolução de livros
    def devolver_livro(self, id_livro, numero_membro):
        livro = self.buscar_livro_por_id(id_livro)
        membro = next((m for m in self.membros if m.numero_membro == numero_membro), None)

        if livro and membro:
            if livro in membro.historico and not livro.disponivel:
                livro.disponivel = True
                print(f"O livro '{livro.titulo}' foi devolvido por {membro.nome}.")
            else:
                print("Esse livro não está emprestado por este membro.")
        else:
            print("Livro ou membro não encontrado.")

    # Listagens
    def listar_livros(self):
        print("\n--- Catálogo da Biblioteca ---")
        for livro in self.catalogo:
            print(livro)

    def listar_membros(self):
        print("\n--- Membros Registrados ---")
        for membro in self.membros:
            print(membro)


# ----------------- Exemplo de uso -----------------
biblioteca = Biblioteca("Biblioteca Central")

# Adicionando livros
biblioteca.adicionar_livro("Dom Casmurro", "Machado de Assis", 1)
biblioteca.adicionar_livro("O Cortiço", "Aluísio Azevedo", 2)
biblioteca.adicionar_livro("A Moreninha", "Joaquim Manuel de Macedo", 3)

# Adicionando membros
biblioteca.adicionar_membro("João", 101)
biblioteca.adicionar_membro("Maria", 102)

# Listagens iniciais
biblioteca.listar_livros()
biblioteca.listar_membros()

# Empréstimo
biblioteca.emprestar_livro(1, 101)
biblioteca.emprestar_livro(1, 102)  # tentativa de emprestar livro já emprestado

# Devolução
biblioteca.devolver_livro(1, 101)
biblioteca.devolver_livro(2, 102)  # tentativa de devolver livro não emprestado
