from model.database.database import Database


class Usuarios:
    def __init__(self, licenca, login, senha):
        self.__licenca = licenca
        self.__login = login
        self.__senha = senha

    def get_licenca(self):
        return self.__licenca

    def get_login(self):
        return self.__login

    def get_senha(self):
        return self.__senha

    def get_(self, senha):
        return senha

    @staticmethod
    def verificarLogin(login, senha):
        db = Database()
        conexao = db.conectar()
        cursor = conexao.cursor()
        sql = "SELECT senha FROM usuarios WHERE login = %s"
        cursor.execute(sql, (login,))
        resultado = cursor.fetchone()
        db.desconectar(conexao)

        if resultado:
            senha_provida = Usuarios(None, login, senha).get_(senha)
            if resultado[0] == senha_provida:
                print("Login bem-sucedido! Continuando no sistema...")
                return True
            else:
                print("Senha incorreta.")
                return False
        else:
            print("Login não encontrado.")
            return False
