from classUsuarios import Usuarios
from classEmpresas import Empresas
from classPessoas import Pessoas
from classLancamentosFinanceiros import LancamentosFinanceiros

class Interface:

    def login():
        login = input("Login (email): ")
        senha = input("Senha: ")
        if Usuarios.verificarLogin(login, senha):
            print("Acesso concedido. Realize suas operações aqui...")
            # Continuação do sistema após login bem-sucedido

    def main_menu():
        print("1. Menu Empresas") 
        print("2. Menu Pessoas") 
        print("3. Menu Financeiro") 
        print("4. Sair")

    def main():
        while True:
            main_menu()
            escolha = input("Escolha uma opção: ")

            if escolha == '1':
                pessoa = obter_dados_pessoa()
                pessoa.cadastrarPessoa()
            elif escolha == '2':
                Pessoas.selecionarPessoas()
            elif escolha == '3':
                pessoa_id = int(input("ID da Pessoa a ser editada: "))
                pessoa = obter_dados_pessoa()
                pessoa.editarPessoa(pessoa_id)
            elif escolha == '4':
                pessoa_id = int(input("ID da Pessoa a ser deletada: "))
                Pessoas.deletarPessoa(pessoa_id)
            elif escolha == '5':
                break
            else:
                print("Opção inválida, tente novamente.")


if __name__ == "__main__":
    login()
