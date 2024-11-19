import pymysql

class Database:
    def __init__(self):
        self.connection = self.connect()

    def connect(self):
        try:
            return pymysql.connect(host='localhost', user='root', password='admin', db='hitsys')
        except pymysql.MySQLError as e:
            print("Erro ao conectar ao banco de dados:", e)

    def close_connection(self):
        if self.connection:
            self.connection.close()