from model.database.database import Database

class LancamentosFinanceiros:
    def __init__(self, idEmpresa, idPessoa, tipo, num_documento, data_movimento, data_vecto, valor, data_pagamento):
        self.idEmpresa = idEmpresa  # Empresa associada ao lançamento
        self.idPessoa = idPessoa  # Pessoa associada ao lançamento
        self.tipo = tipo  # Tipo de lançamento (receber ou pagar)
        self.num_documento = num_documento  # Número do documento
        self.data_movimento = data_movimento  # Data do movimento financeiro
        self.data_vecto = data_vecto  # Data de vencimento
        self.valor = valor  # Valor do lançamento
        self.data_pagamento = data_pagamento # Data do pagamento (se aplicável)

    def cadastrarLancamento(self):
        db = Database()
        conexao = db.conectar()
        cursor = conexao.cursor()
        sql = "INSERT INTO lancamentosfinanceiros (idEmpresa, idPessoa, idTipoLancamento, numdoc, data_movimento, data_vecto, valor, data_pagamento, idUsuario) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)"
        valores = (self.idEmpresa, self.idPessoa, self.tipo, self.num_documento, self.data_movimento, self.data_vecto, self.valor, self.data_pagamento, 1)
        cursor.execute(sql, valores)
        conexao.commit()
        print("Lançamento financeiro cadastrado com sucesso!")
        db.desconectar(conexao)

    @staticmethod
    def selecionarLancamentos():
        db = Database()
        conexao = db.conectar()
        cursor = conexao.cursor()
        cursor.execute("SELECT * FROM lancamentosfinanceiros")
        resultados = cursor.fetchall()
        for linha in resultados:
            print(linha)
        db.desconectar(conexao)

    def editarLancamento(self, lancamento_id):
        db = Database()
        conexao = db.conectar()
        cursor = conexao.cursor()
        sql = "UPDATE lancamentosfinanceiros SET idEmpresa=%s, idPessoa=%s, idTipoLancamento=%s, numdoc=%s, data_movimento=%s, data_vecto=%s, valor=%s, data_pagamento=%s WHERE idLancamentoFinanceiro=%s"
        valores = (self.idEmpresa, self.idPessoa, self.tipo, self.num_documento, self.data_movimento, self.data_vecto, self.valor, self.data_pagamento, lancamento_id)
        cursor.execute(sql, valores)
        conexao.commit()
        print("Lançamento financeiro editado com sucesso!")
        db.desconectar(conexao)

    @staticmethod
    def deletarLancamento(lancamento_id):
        db = Database()
        conexao = db.conectar()
        cursor = conexao.cursor()
        sql = "DELETE FROM lancamentosfinanceiros WHERE idLancamentoFinanceiro=%s"
        cursor.execute(sql, (lancamento_id,))
        conexao.commit()
        print("Lançamento financeiro deletado com sucesso!")
        db.desconectar(conexao)
