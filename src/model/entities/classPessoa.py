from abc import ABC, abstractmethod

# Classe abstrata que representa uma pessoa
class Pessoa(ABC):
    def __init__(self, tipo_cadastro, nome_razao_social, nome_fantasia_apelido, tipo_pessoa, contribuinte, endereco, n, bairro, complemento, cep, municipio, uf, telefone, email):
        # Atributos básicos de uma pessoa
        self.nome_razao_social = nome_razao_social  # Nome ou razão social
        self.tipo_cadastro = tipo_cadastro  # Tipo de cadastro (físico ou jurídico)
        self.nome_fantasia_apelido = nome_fantasia_apelido  # Nome fantasia ou apelido
        self.tipo_pessoa = tipo_pessoa  # Tipo de pessoa (Física ou Jurídica)
        self.contribuinte = contribuinte  # Informação se é contribuinte ou não
        self.endereco = endereco  # Endereço da pessoa
        self.n = n  # Número do endereço
        self.bairro = bairro  # Bairro
        self.complemento = complemento  # Complemento do endereço
        self.cep = cep  # Código Postal
        self.municipio = municipio  # Município
        self.uf = uf  # Unidade Federativa (estado)
        self.telefone = telefone  # Telefone de contato
        self.email = email  # Endereço de e-mail

    @abstractmethod
    def get_documento(self):
        # Método abstrato para obter o documento (CPF ou CNPJ)
        pass

# Classe que representa uma pessoa física, herda de Pessoa
class PessoaFisica(Pessoa):
    def __init__(self, tipo_cadastro, nome_razao_social, nome_fantasia_apelido, tipo_pessoa, cpf, rg, contribuinte, endereco, n, bairro, complemento, cep, municipio, uf, telefone, email):
        super().__init__(tipo_cadastro, nome_razao_social, nome_fantasia_apelido, tipo_pessoa, contribuinte, endereco, n, bairro, complemento, cep, municipio, uf, telefone, email)
        # Atributos específicos para pessoa física
        self.cpf = cpf  # Cadastro de Pessoa Física
        self.rg = rg    # Registro Geral (documento de identidade)

    def get_documento(self):
        # Retorna o CPF como documento da pessoa física
        return self.cpf
    
    def cadastrarPessoa(self):
        pass

    def consultarPessoa(self):
        pass

# Classe que representa uma pessoa jurídica, herda de Pessoa
class PessoaJuridica(Pessoa):
    def __init__(self, tipo_cadastro, nome_razao_social, nome_fantasia_apelido, tipo_pessoa, cnpj, ie, contribuinte, endereco, n, bairro, complemento, cep, municipio, uf, telefone, email):
        super().__init__(tipo_cadastro, nome_razao_social, nome_fantasia_apelido, tipo_pessoa, contribuinte, endereco, n, bairro, complemento, cep, municipio, uf, telefone, email)
        # Atributos específicos para pessoa jurídica
        self.cnpj = cnpj  # Cadastro Nacional da Pessoa Jurídica
        self.ie = ie      # Inscrição Estadual

    def get_documento(self):
        # Retorna o CNPJ como documento da pessoa jurídica
        return self.cnpj
    
    def cadastrarPessoa(self):
        pass

    def consultarPessoa(self):
        pass
