from abc import ABC, abstractmethod


class LancamentoFinanceiro(ABC):
    def __init__(self, empresa, tipo, num_documento, data_movimento, data_vecto, valor, data_pagamento):
        self.empresa = empresa
        self.tipo = tipo
        self.num_documento = num_documento
        self.data_movimento = data_movimento
        self.data_vecto = data_vecto
        self.valor = valor
        self.data_pagamento = data_pagamento

    @abstractmethod
    def get_informacao(self):
        pass


class ContasReceber(LancamentoFinanceiro):
    def __init__(self, empresa, tipo, num_documento, data_movimento, data_vecto, valor, data_pagamento, cliente):
        super().__init__(empresa, tipo, num_documento, data_movimento,
                         data_vecto, valor, data_pagamento)
        self.cliente = cliente

    def get_informacao(self):
        return {
            "empresa": self.empresa.razao_social,
            "tipo": self.tipo,
            "num_documento": self.num_documento,
            "valor": self.valor,
            "cliente": self.cliente.nome_razao_social
        }


class ContasPagar(LancamentoFinanceiro):
    def __init__(self, empresa, tipo, num_documento, data_movimento, data_vecto, valor, data_pagamento, fornecedor):
        super().__init__(empresa, tipo, num_documento, data_movimento,
                         data_vecto, valor, data_pagamento)
        self.fornecedor = fornecedor

    def get_informacao(self):
        return {
            "empresa": self.empresa.razao_social,
            "tipo": self.tipo,
            "num_documento": self.num_documento,
            "valor": self.valor,
            "fornecedor": self.fornecedor.nome_razao_social
        }
