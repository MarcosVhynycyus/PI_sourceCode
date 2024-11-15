import pymysql

class Database:
    def __init__(self):
        self.connection = self.connect()

    def connect(self):
        try:
            return pymysql.connect(host='localhost', user='root', password='admin', db='hitsys')
        except pymysql.MySQLError as e:
            print("Erro ao conectar ao banco de dados:", e)

    def execute_query(self, query, params=None):
        try:
            with self.connection.cursor() as cursor:    
                cursor.execute(query, params)
                return cursor.fetchall()
        except pymysql.MySQLError as e:
            print("Erro ao executar consulta:", e)
            return []

    def execute_command(self, query, params):
        try:
            with self.connection.cursor() as cursor:
                cursor.execute(query, params)
                self.connection.commit()
        except pymysql.MySQLError as e:
            print("Erro ao executar comando:", e)

    def close_connection(self):
        if self.connection:
            self.connection.close()