from classEmpresa import Empresa
from classPessoa import PessoaFisica, PessoaJuridica
from classLancamentosFinanceiros import ContasPagar,ContasReceber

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
lancamentos = []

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
            again = str(input("\nDeseja cadastrar outra empresa (s/n)? "))
            if again == "s":
                continue
            else:
                break
        else:
            continue

def consultarEmpresas():
    print("\n// EMPRESAS CADASTRADAS //")
    i = 1
    for emp in empresas:
        print(f"{i} - {emp.razao_social}")
        i += 1

def cadastrarPessoa():
    while True:
        ps = str(input("\nPessoa física ou pessoa juridica (pf/pj)? "))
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

def consultarPessoas():
    print("\n// PESSOAS CADASTRADAS //\n")
    i = 1
    for pess in pessoas:
        print(f"{i} - {pess.nome_razao_social}")
        i += 1

def lancarContas():
    while True:
        print("\n// DIGITE OS DADOS DOS LANÇAMENTOS //")
        c = str(input("\nContas a pagar ou a receber (cp/cr)? "))
        if c == "cp":
            emp = str(input("\nEmpresa: "))
            tipo = str(input("Tipo: "))
            ndoc = int(input("Numero da documentação: "))
            dm = str(input("Data de movimentação: "))
            dv = str(input("Data de vencimento: "))
            valor = float(input("Valor: "))
            dp = str(input("Data de pagamento: "))
            fn = str(input("Fornecedor: "))
            lanc = ContasPagar(emp, tipo, ndoc, dm, dv, valor, dp, fn)
            lancamentos.append(lanc)
            print("\nDados lançados!")
            again = str(input("\nAdicionar mais lançamentos (s/n)? "))
            if again == "s":
                continue
            else:
                break
        else:
            emp = str(input("\nEmpresa: "))
            tipo = str(input("Tipo: "))
            ndoc = int(input("Numero da documentação: "))
            dm = str(input("Data de movimentação: "))
            dv = str(input("Data de vencimento: "))
            valor = float(input("Valor: "))
            dp = str(input("Data de pagamento: "))
            cl = str(input("Cliente: "))
            lanc = ContasReceber(emp, tipo, ndoc, dm, dv, valor, dp, cl)
            lancamentos.append(lanc)
            print("\nDados lançados!")
            again = str(input("\nAdicionar mais lançamentos (s/n)? "))
            if again == "s":
                continue
            else:
                break

def consultarContas():
    print("\n// LANÇAMENTOS //")
    i = 1
    for l in lancamentos:
        print(f"\nLançamento n - {i}\n")
        l.get_informacao()
        i += 1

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
                consultarPessoas()
            case 5:
                lancarContas()
            case 6:
                consultarContas()
            case _:
                break
            #teste v2 qvdcovwdcuyvc