from model.database.classDatabase import Database
from model.entities.classUsuario import Usuario

db = Database

def cadastroUsuario():
    print("Cadastre seu usuario: ")
    licenca = str(input("Licença: "))
    login = str(input("Login: "))
    senha = str(input("Senha: "))
    user = Usuario(licenca, login, senha)
    query = "insert into usuario(licenca, login, senha) values (%s, %s, %s)"
    val = (user.getLicenca(), user.getLogin(), user.getSenha())
    print(type(db))
    print(f"Query: {query}")
    print(f"Values: {val}")
    db.executar_comando(query, val)    