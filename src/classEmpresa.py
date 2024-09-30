class Empresa:
    def __init__(self, razao_social, nome_fantasia, regime, cnpj, ie, endereco, n, bairro, complemento, cep, municipio, uf, telefone, email):
        # Nome oficial da empresa
        self.razao_social = razao_social
        # Nome usado para fins comerciais
        self.nome_fantasia = nome_fantasia
        # Regime tributário da empresa
        self.regime = regime
        # Cadastro Nacional da Pessoa Jurídica
        self.cnpj = cnpj
        # Inscrição Estadual
        self.ie = ie
        # Endereço da empresa
        self.endereco = endereco
        # Número do endereço
        self.n = n
        # Bairro onde a empresa está localizada
        self.bairro = bairro
        # Complemento do endereço (se houver)
        self.complemento = complemento
        # Código Postal
        self.cep = cep
        # Município onde a empresa está situada
        self.municipio = municipio
        # Unidade Federativa (estado)
        self.uf = uf
        # Telefone de contato da empresa
        self.telefone = telefone
        # Endereço de e-mail da empresa
        self.email = email
