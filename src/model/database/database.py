import pymysql
from pymysql.err import MySQLError

class Database:
    def __init__(self, host='localhost', user='root', password='admin', database='hitsys_db'):
        self.host = host
        self.user = user
        self.password = password
        self.database = database

    def conectar(self):
        try:
            conexao = pymysql.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database
            )
            print("Conexão ao banco de dados bem-sucedida!")
            return conexao
        except MySQLError as e:
            print(f"Erro ao conectar ao banco de dados: {e}")
            return None

    def desconectar(self, conexao):
        if conexao:
            conexao.close()
            print("Conexão ao banco de dados encerrada.")

# Exemplo de uso da classe Database
if __name__ == "__main__":
    db = Database()
    conexao = db.conectar()
    if conexao:
        db.desconectar(conexao)
