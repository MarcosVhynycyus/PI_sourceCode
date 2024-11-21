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

    def main(self):
        while True:

            self.main_menu()
            escolha = input("Escolha uma opção: ")
            
            match escolha:
                case 1:
                    pessoa = obter_dados_pessoa()
                    pessoa.cadastrarPessoa()

                case 2:
                    Pessoas.selecionarPessoas()

                case 3:
                    pessoa_id = int(input("ID da Pessoa a ser editada: "))
                    pessoa = obter_dados_pessoa()
                    pessoa.editarPessoa(pessoa_id)

                case 4:
                    pessoa_id = int(input("ID da Pessoa a ser deletada: "))
                    Pessoas.deletarPessoa(pessoa_id)

                case 5:
                    break

                case _:
                    print("Opção inválida, tente novamente.")


if __name__ == "__main__":
    login()
