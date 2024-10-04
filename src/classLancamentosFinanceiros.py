from abc import ABC, abstractmethod

# Classe abstrata para lançamentos financeiros
class LancamentoFinanceiro(ABC):
    def __init__(self, empresa, tipo, num_documento, data_movimento, data_vecto, valor, data_pagamento):
        # Atributos do lançamento financeiro
        self.empresa = empresa  # Empresa associada ao lançamento
        self.tipo = tipo  # Tipo de lançamento (receber ou pagar)
        self.num_documento = num_documento  # Número do documento
        self.data_movimento = data_movimento  # Data do movimento financeiro
        self.data_vecto = data_vecto  # Data de vencimento
        self.valor = valor  # Valor do lançamento
        self.data_pagamento = data_pagamento  # Data do pagamento (se aplicável)

    @abstractmethod
    def get_informacao(self):
        # Método abstrato para obter informações do lançamento
        pass

# Classe para contas a receber, herda de LancamentoFinanceiro
class ContasReceber(LancamentoFinanceiro):
    def __init__(self, empresa, tipo, num_documento, data_movimento, data_vecto, valor, data_pagamento, cliente):
        super().__init__(empresa, tipo, num_documento, data_movimento, data_vecto, valor, data_pagamento)
        # Atributo adicional para o cliente
        self.cliente = cliente

    def get_informacao(self):
        # Retorna informações específicas do lançamento de contas a receber
        print (
            f"Empresa: {self.empresa}\n"
            f"Tipo: {self.tipo}\n"
            f"Num do documento: {self.num_documento}\n"
            f"Valor: {self.valor}\n"
            #f"cliente: {self.cliente.nome_razao_social}\n"
        )

# Classe para contas a pagar, herda de LancamentoFinanceiro
class ContasPagar(LancamentoFinanceiro):
    def __init__(self, empresa, tipo, num_documento, data_movimento, data_vecto, valor, data_pagamento, fornecedor):
        super().__init__(empresa, tipo, num_documento, data_movimento, data_vecto, valor, data_pagamento)
        # Atributo adicional para o fornecedor
        self.fornecedor = fornecedor

    def get_informacao(self):
        # Retorna informações específicas do lançamento de contas a pagar
        print (
            f"Empresa: {self.empresa}\n"
            f"Tipo: {self.tipo}\n"
            f"Num do Documento: {self.num_documento}\n"
            f"Valor: {self.valor}\n"
            #f"fornecedor: {self.fornecedor.nome_razao_social}\n"
        )
