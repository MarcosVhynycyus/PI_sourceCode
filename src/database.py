import mysql.connector
from mysql.connector import Error

class Database:
    def __init__(self, host='localhost', user='root', password='1234', database='hitsys_db'):
        self.host = host
        self.user = user
        self.password = password
        self.database = database

    def conectar(self):
        try:
            conexao = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database
            )
            if conexao.is_connected():
                return conexao
        except Error as e:
            print(f"Erro ao conectar ao banco de dados: {e}")
            return None

    def desconectar(self, conexao):
        if conexao.is_connected():
            conexao.close()

