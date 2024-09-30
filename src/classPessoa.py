from abc import ABC, abstractmethod

class Pessoa(ABC):
    def __init__(self, tipo_cadastro, nome_razao_social, nome_fantasia_apelido, tipo_pessoa, contribuinte, endereco,
                 n, bairro, complemento, cep, municipio, uf, telefone, email):
        self.nome_razao_social = nome_razao_social
        self.tipo_cadastro = tipo_cadastro
        self.nome_fantasia_apelido = nome_fantasia_apelido
        self.tipo_pessoa = tipo_pessoa
        self.contribuinte = contribuinte
        self.endereco = endereco
        self.n = n
        self.bairro = bairro
        self.complemento = complemento
        self.cep = cep
        self.municipio = municipio
        self.uf = uf
        self.telefone = telefone
        self.email = email

    @abstractmethod
    def get_documento(self):
        pass

class PessoaFisica(Pessoa):
    def __init__(self, tipo_cadastro, nome_razao_social, nome_fantasia_apelido, tipo_pessoa, cpf, rg,
                 contribuinte, endereco, n, bairro, complemento, cep, municipio, uf, telefone, email):
        super().__init__(tipo_cadastro, nome_razao_social, nome_fantasia_apelido, tipo_pessoa, contribuinte,
                         endereco, n, bairro, complemento, cep, municipio, uf, telefone, email)
        self.cpf = cpf
        self.rg = rg

    def get_documento(self):
        return self.cpf

class PessoaJuridica(Pessoa):
    def __init__(self, tipo_cadastro, nome_razao_social, nome_fantasia_apelido, tipo_pessoa, cnpj, ie,
                 contribuinte, endereco, n, bairro, complemento, cep, municipio, uf, telefone, email):
        super().__init__(tipo_cadastro, nome_razao_social, nome_fantasia_apelido, tipo_pessoa,
                         contribuinte, endereco, n, bairro, complemento, cep, municipio, uf, telefone, email)
        self.cnpj = cnpj
        self.ie = ie

    def get_documento(self):
        return self.cnpj