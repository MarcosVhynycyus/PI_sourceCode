from model.database.database import Database

class Empresas:
    def __init__(self, razao_social, cnpj, logradouro, bairro, n, complemento, cep, municipio, uf, telefone):
        self.razao_social = razao_social
        self.cnpj = cnpj
        self.logradouro = logradouro
        self.bairro = bairro
        self.n = n
        self.complemento = complemento
        self.cep = cep
        self.municipio = municipio
        self.uf = uf
        self.telefone = telefone

    def cadastrarEmpresa(self):
        db = Database()
        conexao = db.conectar()
        cursor = conexao.cursor()
        sql = "INSERT INTO empresas (razao_social, cnpj, logradouro, bairro, n, complemento, cep, municipio, uf, telefone, idUsuario) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"
        valores = (self.razao_social, self.cnpj, self.logradouro, self.bairro, self.n, self.complemento, self.cep, self.municipio, self.uf, self.telefone, 1)
        cursor.execute(sql, valores)
        conexao.commit()
        print("Empresa cadastrada com sucesso!")
        db.desconectar(conexao)

    @staticmethod
    def selecionarEmpresas():
        db = Database()
        conexao = db.conectar()
        cursor = conexao.cursor()
        cursor.execute("SELECT * FROM empresas")
        resultados = cursor.fetchall()
        for linha in resultados:
            print(linha)
        db.desconectar(conexao)

    def editarEmpresa(self, empresa_id):
        db = Database()
        conexao = db.conectar()
        cursor = conexao.cursor()
        sql = "UPDATE empresas SET razao_social=%s, cnpj=%s, logradouro=%s, bairro=%s, n=%s, complemento=%s, cep=%s, municipio=%s, uf=%s, telefone=%s WHERE idEmpresa=%s"
        valores = (self.razao_social, self.cnpj, self.logradouro, self.bairro, self.n, self.complemento, self.cep, self.municipio, self.uf, self.telefone, empresa_id)
        cursor.execute(sql, valores)
        conexao.commit()
        print("Empresa editada com sucesso!")
        db.desconectar(conexao)

    @staticmethod
    def deletarEmpresa(empresa_id):
        db = Database()
        conexao = db.conectar()
        cursor = conexao.cursor()
        sql = "DELETE FROM empresas WHERE idEmpresa=%s"
        cursor.execute(sql, (empresa_id,))
        conexao.commit()
        print("Empresa deletada com sucesso!")
        db.desconectar(conexao)
