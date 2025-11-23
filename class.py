import hashlib
import sqlite3

conexão = sqlite3.connect("pessoas.db")
cursor = conexão.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS pessoas (
    id  INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    senha_hash TEXT NOT NULL
);
""")

conexão.commit()

class Usuario:

    def __init__(self, nome, email, senha):

        self.nome = nome
        self.email = email
        self.senha_hash = self.cripitografar_senha(senha)

    def cripitografar_senha(self, senha):
        return hashlib.sha256(senha.encode()).hexdigest()
        

    def validar_senha(self, senha_digitada):
        return self.senha_hash == self.cripitografar_senha(senha_digitada)
    

class SistemaUsuarios:

    def registrar(self, nome, email, senha):

        senha_hash = hashlib.sha256(senha.encode()).hexdigest()
        try:
            cursor.execute(
                "INSERT INTO pessoas (nome, email, senha_hash) VALUES (?, ?, ?)",
                (nome, email, senha_hash)
            )
            conexão.commit()
            print("Cadastro realizado com sucesso!")

        except sqlite3.IntegrityError:
            print("Email ja cadastrado!")


    def login(self, email, senha):

        cursor.execute("SELECT nome, senha_hash FROM pessoas WHERE email = ?", (email,))
        resultado = cursor.fetchone()

        if resultado is None:
            print("Email não encontado!")
            return
        
        nome, senha_salva = resultado
        senha_digitada = hashlib.sha256(senha.encode()).hexdigest()

        if senha_digitada == senha_salva:

            print(f"Bem vindo, {nome}! você entrou no sistema")

        else:

            print("Senha ou Email invalido!")
    
sistema = SistemaUsuarios()

while True:
    print("1- Registrar")
    print("2- Login")
    print("3- Sair")

    try:
        aa = int(input("Escolha: "))

    except ValueError:
        continue

    if aa == 1:
        nome = input("Nome: ")

        senha = input("Senha: ")
        
        email = input("Email: ")
        
        sistema.registrar(nome, email, senha)

    elif aa == 2:

        email = input("Email: ")

        senha = input("Senha: ")

        sistema.login(email, senha)

    else:
        break