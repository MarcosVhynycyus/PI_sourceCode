from classUsuarios import Usuarios


def login():
    login = input("Login (email): ")
    senha = input("Senha: ")
    if Usuarios.verificarLogin(login, senha):
        print("Acesso concedido. Realize suas operações aqui...")
        # Continuação do sistema após login bem-sucedido


if __name__ == "__main__":
    login()
