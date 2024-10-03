from classEmpresa import Empresa

empresas = []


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
                while True:
                    print("// REGISTRE OS DADOS DA EMPRESA // \n")
                    rs = str(input("Nome real da empresa: "))
                    nf = str(input("Nome fantasia da empresa: "))
                    reg = str(input("Regime da empresa: "))
                    cnpj = str(input("CNPJ da empresa: "))
                    ie = str(input("Inscrição estadual da empresa: "))
                    n = int(input("Número da empresa: "))
                    br = str(input("Bairro da empresa: "))
                    cpl = str(input("Complemento do endereço: "))
                    cep = int(input("CEP onde está alocado a empresa: "))
                    mnp = str(input("Cidade onde está alocada a empresa: "))
                    uf = str(input("Estado onde está alocado a empresa: "))
                    tel = int(input("Telefone de contato da empresa: "))
                    email = str(input("Email para contato da empresa: "))
                    emp = Empresa(rs, nf, reg, cnpj, ie, n, br, cpl, cep, mnp, uf, uf, tel, email)

                    check = str(input("\nOs dados estão corretos (s/n)?"))
                    if check == "s":
                        empresas.append(emp)
                        print("\nEmpresa registrada com sucesso!")
                        prosseguir = str(input("Deseja cadastrar outra empresa (s/n)?"))
                        if prosseguir == "s":
                            continue
                        else:
                            break
                    else:
                        continue

        break