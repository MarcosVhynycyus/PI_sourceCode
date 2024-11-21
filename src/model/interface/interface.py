from model.entities.classEmpresas import Empresas
from model.entities.classLancamentosFinanceiros import LancamentosFinanceiros
from model.entities.classPessoas import Pessoas
from model.entities.classUsuarios import Usuarios


class Interface:

    @staticmethod
    def login():
        login = input("Login (email): ")
        senha = input("Senha: ")
        if Usuarios.verificarLogin(login, senha):
            print("//////// HITSYS ////////")

    # MENU PRINCIPAL
    @staticmethod
    def main_menu():
        print("1. Menu Empresas") 
        print("2. Menu Pessoas") 
        print("3. Menu Financeiro") 
        print("4. Sair")

    @staticmethod
    def main():
        while True:
            Interface.main_menu()
            escolha = input("Escolha uma opção: ")

            if escolha == '1':
                Interface.main_menu_empresas()
            elif escolha == '2':
                Interface.main_menu_pessoas()
            elif escolha == '3':
                Interface.main_menu_financeiro()
            elif escolha == '4':
                break
            else:
                print("Opção inválida, tente novamente.")

    # MENU EMPRESAS
    @staticmethod
    def menu_empresas():
        print("1. Cadastrar Empresa")
        print("2. Selecionar Empresas")
        print("3. Editar Empresa")
        print("4. Deletar Empresa")
        print("5. Sair")

    @staticmethod
    def obter_dados_empresa():
        razao_social = input("Razão Social: ")
        cnpj = input("CNPJ: ")
        logradouro = input("Logradouro: ")
        bairro = input("Bairro: ")
        n = input("Número: ")
        complemento = input("Complemento: ")
        cep = input("CEP: ")
        municipio = input("Município: ")
        uf = input("UF: ")
        telefone = input("Telefone: ")
        return Empresas(razao_social, cnpj, logradouro, bairro, n, complemento, cep, municipio, uf, telefone)

    @staticmethod
    def main_menu_empresas():
        while True:
            Interface.menu_empresas()
            escolha = input("Escolha uma opção: ")

            if escolha == '1':
                empresa = Interface.obter_dados_empresa()
                empresa.cadastrarEmpresa()
            elif escolha == '2':
                Empresas.selecionarEmpresas()
            elif escolha == '3':
                empresa_id = int(input("ID da Empresa a ser editada: "))
                empresa = Interface.obter_dados_empresa()
                empresa.editarEmpresa(empresa_id)
            elif escolha == '4':
                empresa_id = int(input("ID da Empresa a ser deletada: "))
                Empresas.deletarEmpresa(empresa_id)
            elif escolha == '5':
                break
            else:
                print("Opção inválida, tente novamente.")

    # MENU PESSOAS
    @staticmethod
    def menu_pessoas():
        print("1. Cadastrar Pessoa")
        print("2. Selecionar Pessoas")
        print("3. Editar Pessoa")
        print("4. Deletar Pessoa")
        print("5. Sair")

    @staticmethod
    def obter_dados_pessoa():
        razao_social = input("Razão Social: ")
        tipo_cadastro = input("Tipo de Cadastro (Cliente, Fornecedor ou Ambos): ")
        tipo_pessoa = input("Tipo de Pessoa (Física ou Jurídica): ")
        cnpj_cpf = input("CNPJ ou CPF: ")
        logradouro = input("Logradouro: ")
        bairro = input("Bairro: ")
        n = input("Número: ")
        complemento = input("Complemento: ")
        cep = input("CEP: ")
        municipio = input("Município: ")
        uf = input("UF: ")
        telefone = input("Telefone: ")
        return Pessoas(razao_social, tipo_cadastro, tipo_pessoa, cnpj_cpf, logradouro, bairro, n, complemento, cep, municipio, uf, telefone)

    @staticmethod
    def main_menu_pessoas():
        while True:
            Interface.menu_pessoas()
            escolha = input("Escolha uma opção: ")

            if escolha == '1':
                pessoa = Interface.obter_dados_pessoa()
                pessoa.cadastrarPessoa()
            elif escolha == '2':
                Pessoas.selecionarPessoas()
            elif escolha == '3':
                pessoa_id = int(input("ID da Pessoa a ser editada: "))
                pessoa = Interface.obter_dados_pessoa()
                pessoa.editarPessoa(pessoa_id)
            elif escolha == '4':
                pessoa_id = int(input("ID da Pessoa a ser deletada: "))
                Pessoas.deletarPessoa(pessoa_id)
            elif escolha == '5':
                break
            else:
                print("Opção inválida, tente novamente.")

    # MENU FINANCEIRO
    @staticmethod
    def menu_financeiro():
        print("1. Cadastrar Lançamento Financeiro")
        print("2. Selecionar Lançamentos Financeiros")
        print("3. Editar Lançamento Financeiro")
        print("4. Deletar Lançamento Financeiro")
        print("5. Sair")

    @staticmethod
    def obter_dados_lancamento():
        idEmpresa = int(input("ID da Empresa: "))
        idPessoa = int(input("ID da Pessoa: "))
        tipo = input("Tipo de Lançamento (receber/pagar): ")
        num_documento = input("Número do Documento: ")
        data_movimento = input("Data do Movimento (YYYY-MM-DD): ")
        data_vecto = input("Data de Vencimento (YYYY-MM-DD): ")
        valor = float(input("Valor: "))
        data_pagamento = input("Data de Pagamento (YYYY-MM-DD, se aplicável): ")
        return LancamentosFinanceiros(idEmpresa, idPessoa, tipo, num_documento, data_movimento, data_vecto, valor, data_pagamento)

    @staticmethod
    def main_menu_financeiro():
        while True:
            Interface.menu_financeiro()
            escolha = input("Escolha uma opção: ")

            if escolha == '1':
                lancamento = Interface.obter_dados_lancamento()
                lancamento.cadastrarLancamento()
            elif escolha == '2':
                LancamentosFinanceiros.selecionarLancamentos()
            elif escolha == '3':
                lancamento_id = int(input("ID do Lançamento a ser editado: "))
                lancamento = Interface.obter_dados_lancamento()
                lancamento.editarLancamento(lancamento_id)
            elif escolha == '4':
                lancamento_id = int(input("ID do Lançamento a ser deletado: "))
                LancamentosFinanceiros.deletarLancamento(lancamento_id)
            elif escolha == '5':
                break
            else:
                print("Opção inválida, tente novamente.")
