from model.database.database import Database


class Pessoas:
    def __init__(self, razao_social, tipo_cadastro, tipo_pessoa, cnpj_cpf, logradouro,
                 bairro, n, complemento, cep, municipio, uf, telefone):
        self.razao_social = razao_social  # Razão social
        # Tipo de cadastro (Cliente, Fornecedor ou Ambos)
        self.tipo_cadastro = tipo_cadastro
        self.tipo_pessoa = tipo_pessoa  # Tipo de pessoa (Física ou Jurídica)
        self.cnpj_cpf = cnpj_cpf  # CNPJ ou CPF
        self.logradouro = logradouro  # Logradouro
        self.bairro = bairro  # Bairro
        self.n = n  # Número
        self.complemento = complemento  # Complemento
        self.cep = cep  # CEP
        self.municipio = municipio  # Município
        self.uf = uf  # UF
        self.telefone = telefone  # Telefone

    def cadastrarPessoa(self):
        db = Database()
        conexao = db.conectar()
        cursor = conexao.cursor()
        sql = "INSERT INTO pessoas (idTipoCadastro, idTipoPessoa, razao_social, cnpj_cpf, logradouro, bairro, n, complemento, cep, municipio, uf, telefone, idUsuario) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"
        valores = (self.tipo_cadastro, self.tipo_pessoa, self.razao_social, self.cnpj_cpf, self.logradouro,
                   self.bairro, self.n, self.complemento, self.cep, self.municipio, self.uf, self.telefone, 1)
        cursor.execute(sql, valores)
        conexao.commit()
        print("Pessoa cadastrada com sucesso!")
        db.desconectar(conexao)

    @staticmethod
    def selecionarPessoas():
        db = Database()
        conexao = db.conectar()
        cursor = conexao.cursor()
        cursor.execute("SELECT * FROM pessoas")
        resultados = cursor.fetchall()
        for linha in resultados:
            print(linha)
        db.desconectar(conexao)

    def editarPessoa(self, pessoa_id):
        db = Database()
        conexao = db.conectar()
        cursor = conexao.cursor()
        sql = "UPDATE pessoas SET razao_social=%s, idTipoCadastro=%s, idTipoPessoa=%s, cnpj_cpf=%s, logradouro=%s, bairro=%s, n=%s, complemento=%s, cep=%s, municipio=%s, uf=%s, telefone=%s WHERE idPessoas=%s"
        valores = (self.razao_social, self.tipo_cadastro, self.tipo_pessoa, self.cnpj_cpf, self.logradouro,
                   self.bairro, self.n, self.complemento, self.cep, self.municipio, self.uf, self.telefone, pessoa_id)
        cursor.execute(sql, valores)
        conexao.commit()
        print("Pessoa editada com sucesso!")
        db.desconectar(conexao)

    @staticmethod
    def deletarPessoa(pessoa_id):
        db = Database()
        conexao = db.conectar()
        cursor = conexao.cursor()
        sql = "DELETE FROM pessoas WHERE idPessoas=%s"
        cursor.execute(sql, (pessoa_id,))
        conexao.commit()
        print("Pessoa deletada com sucesso!")
        db.desconectar(conexao)
