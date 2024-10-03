from classEmpresa import Empresa
from classPessoa import Pessoa, PessoaFisica, PessoaJuridica

empresas = []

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

if __name__ == "__main__":
    while True:
        print("//////////////////// MENU ////////////////////\n")
        print(
            "1 - Cadastro de Empresa \n"
            "2 - Consultar empresas \n"
            "3 - Cadastro de Pessoa \n"
            "4 - Cadastro de Cliente \n"
            "5 - Consultar Clientes \n"
            "6 - Lançamentos Finançeiros \n"
            "7 - Sair \n"
        )
        n = int(input("Selecione uma opção: "))
        match n:
            case 1:
                cadastrarEmpresa()
            case 2:
                break
            case 3:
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
                            pessoa = PessoaFisica(nrs, tc, nfa, tp, ctr, edr, n, br, cpl, cep, mcp, uf, tel, email, cpf, rg)
                            print("\nPessoa cadastrada com sucesso!")
                            break
                        else:
                            continue

                    else:
                        nrs = str(input("Nome ou razão social: "))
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
                        cnpj = int(input("CNPJ: "))
                        ie = int(input("Inscrição estadual: "))
                        
                        check = str(input("\nOs dados estão corretos (s/n)? "))
                        if check == "s":
                            pessoa = PessoaJuridica(nrs, tc, nfa, tp, ctr, edr, n, br, cpl, cep, mcp, uf, tel, email, cnpj, ie)
                            print("\nPessoa cadastrada com sucesso!")
                            break
                        else:
                            continue

            case _:
                break
