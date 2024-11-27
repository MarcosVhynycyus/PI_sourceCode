import curses
import os
from model.entities.classEmpresas import Empresas
from model.entities.classLancamentosFinanceiros import LancamentosFinanceiros
from model.entities.classPessoas import Pessoas
from model.entities.classUsuarios import Usuarios


class Interface:

    @staticmethod
    def login():
        while True:
            login = input("Login (email): ")
            senha = input("Senha: ")
            if Usuarios.verificarLogin(login, senha):
                Interface.limpar_tela()
                break
            else:
                Interface.limpar_tela()
                print("Reescreva as credenciais.")

    # MENU PRINCIPAL
    @staticmethod
    def main_menu(stdscr):
        # Configurações iniciais do curses
        curses.curs_set(0)
        curses.start_color()
        curses.init_pair(1, curses.COLOR_BLACK, curses.COLOR_WHITE)

        # Opções do menu
        options = ["Empresa", "Pessoa", "Financeiro", "Sair"]
        current_option = 0

        while True:
            # Limpa a tela
            stdscr.clear()

            # Calcula o tamanho da tela para centralizar
            height, width = stdscr.getmaxyx()
            title = "HITSYS"
            title_x = (width - len(title)) // 2

            # Exibe o título
            stdscr.addstr(0, title_x, title, curses.A_BOLD)

            # Exibe as opções do menu
            for idx, option in enumerate(options):
                x = (width - len(option)) // 2
                y = idx + 2  # Abaixo do título
                if idx == current_option:
                    stdscr.addstr(y, x, option, curses.color_pair(1))
                else:
                    stdscr.addstr(y, x, option)

            # Atualiza a tela
            stdscr.refresh()

            # Captura a entrada do usuário
            key = stdscr.getch()

            # Navegação
            if key == curses.KEY_UP and current_option > 0:
                current_option -= 1
            elif key == curses.KEY_DOWN and current_option < len(options) - 1:
                current_option += 1
            elif key == ord('\n'):  # Enter para selecionar
                return current_option + 1  # Retorna o índice da opção + 1

    @staticmethod
    def main():
        while True:
            #curses.wrapper(Interface.main_menu)
            escolha = curses.wrapper(Interface.main_menu)

            match escolha:
                case 1:
                    Interface.main_menu_empresas()
                case 2:
                    Interface.main_menu_pessoas()
                case 3:
                    Interface.main_menu_financeiro()
                case 4:
                    break

    # MENU EMPRESAS
    @staticmethod
    def menu_empresas(stdscr):
        # Configurações iniciais do curses
        curses.curs_set(0)
        curses.start_color()
        curses.init_pair(1, curses.COLOR_BLACK, curses.COLOR_WHITE)

        # Opções do menu
        options = ["Cadastrar Empresa", "Selecionar Empresa", "Editar Empresa", "Deletar Empresa", "Sair"]
        current_option = 0

        while True:
            # Limpa a tela
            stdscr.clear()

            # Calcula o tamanho da tela para centralizar
            height, width = stdscr.getmaxyx()
            title = "MENU EMPRESA"
            title_x = (width - len(title)) // 2

            # Exibe o título
            stdscr.addstr(0, title_x, title, curses.A_BOLD)

            # Exibe as opções do menu
            for idx, option in enumerate(options):
                x = (width - len(option)) // 2
                y = idx + 2  # Abaixo do título
                if idx == current_option:
                    stdscr.addstr(y, x, option, curses.color_pair(1))
                else:
                    stdscr.addstr(y, x, option)

            # Atualiza a tela
            stdscr.refresh()

            # Captura a entrada do usuário
            key = stdscr.getch()

            # Navegação
            if key == curses.KEY_UP and current_option > 0:
                current_option -= 1
            elif key == curses.KEY_DOWN and current_option < len(options) - 1:
                current_option += 1
            elif key == ord('\n'):  # Enter para selecionar
                return current_option + 1  # Retorna o índice da opção + 1
            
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
            #curses.wrapper(Interface.menu_empresas)
            escolha = curses.wrapper(Interface.menu_empresas)

            if escolha == 1:
                empresa = Interface.obter_dados_empresa()
                empresa.cadastrarEmpresa()
            elif escolha == 2:
                while True:
                    Empresas.selecionarEmpresas()
                    enter = input("\n Aperte ENTER para voltar.")
                    break
            elif escolha == 3:
                empresa_id = int(input("ID da Empresa a ser editada: "))
                empresa = Interface.obter_dados_empresa()
                empresa.editarEmpresa(empresa_id)
            elif escolha == 4:
                empresa_id = int(input("ID da Empresa a ser deletada: "))
                Empresas.deletarEmpresa(empresa_id)
            elif escolha == 5:
                break
            
    # MENU PESSOAS
    @staticmethod
    def menu_pessoas(stdscr):
        # Configurações iniciais do curses
        curses.curs_set(0)
        curses.start_color()
        curses.init_pair(1, curses.COLOR_BLACK, curses.COLOR_WHITE)

        # Opções do menu
        options = ["Cadastrar Pessoa", "Selecionar Pessoa", "Atualizar Pessoas", "Deletar Pessoa", "Sair"]
        current_option = 0

        while True:
            # Limpa a tela
            stdscr.clear()

            # Calcula o tamanho da tela para centralizar
            height, width = stdscr.getmaxyx()
            title = "Menu Pessoas"
            title_x = (width - len(title)) // 2

            # Exibe o título
            stdscr.addstr(0, title_x, title, curses.A_BOLD)

            # Exibe as opções do menu
            for idx, option in enumerate(options):
                x = (width - len(option)) // 2
                y = idx + 2  # Abaixo do título
                if idx == current_option:
                    stdscr.addstr(y, x, option, curses.color_pair(1))
                else:
                    stdscr.addstr(y, x, option)

            # Atualiza a tela
            stdscr.refresh()

            # Captura a entrada do usuário
            key = stdscr.getch()

            # Navegação
            if key == curses.KEY_UP and current_option > 0:
                current_option -= 1
            elif key == curses.KEY_DOWN and current_option < len(options) - 1:
                current_option += 1
            elif key == ord('\n'):  # Enter para selecionar
                return current_option + 1  # Retorna o índice da opção + 1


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
            #curses.wrapper(Interface.menu_pessoas)
            escolha = curses.wrapper(Interface.menu_pessoas)

            if escolha == 1:
                pessoa = Interface.obter_dados_pessoa()
                pessoa.cadastrarPessoa()
            elif escolha == 2:
                while True:
                    Pessoas.selecionarPessoas()
                    enter = input("\n Aperte ENTER para voltar.")
                    break
            elif escolha == 3:
                pessoa_id = int(input("ID da Pessoa a ser editada: "))
                pessoa = Interface.obter_dados_pessoa()
                pessoa.editarPessoa(pessoa_id)
            elif escolha == 4:
                pessoa_id = int(input("ID da Pessoa a ser deletada: "))
                Pessoas.deletarPessoa(pessoa_id)
            elif escolha == 5:
                break
            else:
                print("Opção inválida, tente novamente.")

    # MENU FINANCEIRO
    @staticmethod
    def menu_financeiro(stdscr):
        # Configurações iniciais do curses
        curses.curs_set(0)
        curses.start_color()
        curses.init_pair(1, curses.COLOR_BLACK, curses.COLOR_WHITE)

        # Opções do menu
        options = ["Cadastrar Lançamento Finaceiro", "Selecionar Lançamento Financeiro", "Editar Lançamento Financeiro", "Deletar Lançamento Finaceiro", "Sair"]
        current_option = 0

        while True:
            # Limpa a tela
            stdscr.clear()

            # Calcula o tamanho da tela para centralizar
            height, width = stdscr.getmaxyx()
            title = "Menu Finaceiro"
            title_x = (width - len(title)) // 2

            # Exibe o título
            stdscr.addstr(0, title_x, title, curses.A_BOLD)

            # Exibe as opções do menu
            for idx, option in enumerate(options):
                x = (width - len(option)) // 2
                y = idx + 2  # Abaixo do título
                if idx == current_option:
                    stdscr.addstr(y, x, option, curses.color_pair(1))
                else:
                    stdscr.addstr(y, x, option)

            # Atualiza a tela
            stdscr.refresh()

            # Captura a entrada do usuário
            key = stdscr.getch()

            # Navegação
            if key == curses.KEY_UP and current_option > 0:
                current_option -= 1
            elif key == curses.KEY_DOWN and current_option < len(options) - 1:
                current_option += 1
            elif key == ord('\n'):  # Enter para selecionar
                return current_option + 1  # Retorna o índice da opção + 1

    @staticmethod
    def obter_dados_lancamento():
        idEmpresa = int(input("ID da Empresa: "))
        idPessoa = int(input("ID da Pessoa: "))
        tipo = int(input("Tipo de Lançamento (CREDITO -> 1 / DEBITO -> 2): "))
        num_documento = input("Número do Documento: ")
        data_movimento = input("Data do Movimento (YYYY-MM-DD): ")
        data_vecto = input("Data de Vencimento (YYYY-MM-DD): ")
        valor = float(input("Valor: "))
        data_pagamento = input("Data de Pagamento (YYYY-MM-DD, se aplicável): ")
        return LancamentosFinanceiros(idEmpresa, idPessoa, tipo, num_documento, data_movimento, data_vecto, valor, data_pagamento)

    @staticmethod
    def main_menu_financeiro():
        while True:
            #curses.wrapper(Interface.menu_financeiro)
            escolha = curses.wrapper(Interface.menu_financeiro)

            if escolha == 1:
                lancamento = Interface.obter_dados_lancamento()
                lancamento.cadastrarLancamento()
            elif escolha == 2:
                while True:
                    LancamentosFinanceiros.selecionarLancamentos()
                    enter = input("\n Aperte ENTER para voltar.")
                    break
            elif escolha == 3:
                lancamento_id = int(input("ID do Lançamento a ser editado: "))
                lancamento = Interface.obter_dados_lancamento()
                lancamento.editarLancamento(lancamento_id)
            elif escolha == 4:
                lancamento_id = int(input("ID do Lançamento a ser deletado: "))
                LancamentosFinanceiros.deletarLancamento(lancamento_id)
            elif escolha == 5:
                break
            else:
                print("Opção inválida, tente novamente.")
    
    def limpar_tela():
        comando = 'cls' if os.name == 'nt' else 'clear'
        os.system(comando)