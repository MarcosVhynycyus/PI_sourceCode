from classEmpresa import Empresa
from classPessoa import PessoaFisica, PessoaJuridica

def menu():
    print("\n//////////////////// MENU ////////////////////\n")
    print(
        "1 - Cadastro de empresa \n"
        "2 - Consultar empresas \n"
        "3 - Cadastro de pessoa \n"
        "4 - Consultar pessoa \n"
        "5 - Lançamentos finaceiros \n"
        "6 - Consultar financeiro \n"
        "7 - Sair \n"
    )

empresas = []
pessoas = []

def cadastrarEmpresa():
    while True:
        print("// REGISTRE OS DADOS DA EMPRESA // \n")
        rs = str(input("Nome real da empresa: "))
        nf = str(input("Nome fantasia da empresa: "))
        reg = str(input("Regime da empresa: "))
        cnpj = str(input("CNPJ da empresa: "))
        ie = int(input("Inscrição estadual da empresa: "))
        n = int(input("Número da empresa: "))
        br = str(input("Bairro da empresa: "))
        cpl = str(input("Complemento do endereço: "))
        cep = int(input("CEP onde está alocado a empresa: "))
        mnp = str(input("Cidade onde está alocada a empresa: "))
        uf = str(input("Estado onde está alocado a empresa: "))
        tel = int(input("Telefone de contato da empresa: "))
        email = str(input("Email para contato da empresa: "))
        emp = Empresa(rs, nf, reg, cnpj, ie, n, br, cpl, cep, mnp, uf, uf, tel, email)

        check = str(input("\nOs dados estão corretos (s/n)? "))
        if check == "s":
            empresas.append(emp)
            print("\nEmpresa registrada com sucesso!")
            prosseguir = str(input("\nDeseja cadastrar outra empresa (s/n)? "))
            if prosseguir == "s":
                continue
            else:
                break
        else:
            continue

def consultarEmpresas():
    print("\n// EMPRESAS CADASTRADAS //\n")
    i = 1
    for emp in empresas:
        print(f"{i} - {emp.razao_social}")
        i += 1

def cadastrarPessoa():
    while True:
        ps = str(input("Pessoa física ou pessoa juridica (pf/pj)? "))
        if ps == "pf":
            nrs = str(input("\nNome ou razão social: "))
            tc = str(input("Tipo de cadastro (Físico/Jurídico): "))
            nfa = str(input("Nome fantasia ou apelido: "))
            tp = str(input("Tipo de Pessoa (Física/Jurídica)"))
            ctr = str(input("É contribuinte (s/n)? "))
            edr = str(input("Endereço: "))
            n = int(input("Numero de endereço: "))
            br = str(input("Bairro: "))
            cpl = str(input("Complemento: "))
            cep = int(input("CEP: "))
            mcp = str(input("Município: "))
            uf = str(input("Unidade federativa: "))
            tel = int(input("Telefone: "))
            email = str(input("Email: "))
            cpf = int(input("CPF: "))
            rg = int(input("RG: "))

            check = str(input("\nOs dados estão corretos (s/n)? "))
            if check == "s":
                pessoa = PessoaFisica(tc, nrs, nfa, tp, ctr, edr, n, br, cpl, cep, mcp, uf, tel, email, cpf, rg)
                pessoas.append(pessoa)
                print("\nPessoa cadastrada com sucesso!")
                again = str(input("Deseja cadastrar mais uma pessoa (s/n)? "))
                if again == "s":
                    continue
                else:
                    break
            else:
                continue

        else:
            nrs = str(input("\nNome ou razão social: "))
            tc = str(input("Tipo de cadastro (Físico/Jurídico): "))
            nfa = str(input("Nome fantasia ou apelido: "))
            tp = str(input("Tipo de Pessoa (Física/Jurídica)? "))
            ctr = str(input("É contribuinte (s/n)? "))
            edr = str(input("Endereço: "))
            n = int(input("Numero de endereço: "))
            br = str(input("Bairro: "))
            cpl = str(input("Complemento: "))
            cep = int(input("CEP: "))
            mcp = str(input("Município: "))
            uf = str(input("Unidade federativa: "))
            tel = int(input("Telefone: "))
            email = str(input("Email: "))
            cnpj = int(input("CNPJ: "))
            ie = int(input("Inscrição estadual: "))
            
            check = str(input("\nOs dados estão corretos (s/n)? "))
            if check == "s":
                pessoa = PessoaJuridica(tc, nrs, nfa, tp, ctr, edr, n, br, cpl, cep, mcp, uf, tel, email, cnpj, ie)
                pessoas.append(pessoa)
                print("\nPessoa cadastrada com sucesso!")
                again = str(input("Deseja cadastrar mais uma pessoa (s/n)? "))
                if again == "s":
                    continue
                else:
                    break
            else:
                continue

if __name__ == "__main__":
    while True:
        menu()
        n = int(input("Selecione uma opção: "))
        match n:
            case 1:
                cadastrarEmpresa()
            case 2:
                consultarEmpresas()
            case 3:
                cadastrarPessoa()
            case 4:
                print("\n// PESSOAS CADASTRADAS //\n")
                i = 1
                for pess in pessoas:
                    print(f"{i} - {pess.nome_razao_social}")
                    i += 1
            case _:
                break
