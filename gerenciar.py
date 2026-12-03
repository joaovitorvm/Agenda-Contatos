import validacao

agenda = [
    ["84999999999", "Ana", "ana@email.com", "12/05/2004"],
    ["84988888888", "Carlos", "carlos@email.com", "03/11/2003"],
    ["84977777777", "Maria", "maria@email.com", "20/08/2005"]
]

def menu_gerenciar(agenda):
    resp1 = ''
    while resp1 != '0': 
        print("""     ==== GERENCIAR CONTATOS ====
        (1) - ADICIONAR CONTATO
        (2) - BUSCAR / LISTAR CONTATOS
        (3) - EDITAR CONTATO
        (4) - EXCLUIR CONTATO
        (0) - VOLTAR
              """)
        
        resp1 = input("Escolha a opção desejada: ")
        
        if resp1 == '1':
            print(" === ADICIONAR CONTATOS ===")
            valida_telefone = True
            while valida_telefone:
                print("Informe o número com DDD e 9 adicional\n(somente dígitos):")
                numero = input("|-- Número: ")
                if validacao.valida_telefone(numero):
                    print("Número válido!")
                    valida_telefone = False
                else:
                    print(f" \033[1;31m {'Não conseguimos validar seu número!\nVerifique os dados e tente novamente.'} \033[m ")
                    print()
            print("-" * 30)
            nome = input("|-- Nome: ")
            print("-" * 30)

            valida_email = True
            while valida_email:
                    email = input("|-- E-mail: ")
                    if validacao.validar_email(email):
                        print("E-mail válido!")
                        valida_email = False
                    else:
                        print(f" \033[1;31m {'Não conseguimos validar seu Gmail!\nVerifique o formato e tente novamente.'} \033[m ")
                        print()
            
            valida_aniversario = True
            while valida_aniversario:
                    print("A Data deve ter exatamente 10 caracteres no total (Ex: 00/00/0000)")
                    aniversario = input("|-- Data de Nasc. (DD/MM/AAAA): ")
                    if validacao.valida_aniversario(aniversario):
                        print(" \033[1;32m Data de aniversário armazenada! \033[m ")
                        valida_aniversario = False
                    else:
                        print("Erro: Digite apenas números para dia, mês e ano!")

            contato = [numero, nome, email, aniversario]
            agenda.append(contato)
            print("Contato cadastrado com sucesso!")

        elif resp1 == '2':
            print(" === BUSCAR / LISTAR CONTATOS ===")
            opcao_busca = input("(1) LISTAR TODOS| (2) BUSCAR POR NOME OU TELEFONE : ")
            print()
            if opcao_busca == '1':
                for i in range(len(agenda)):
                    print(f" \033[1;35m Contato {i + 1}: \033[m ")
                    for j in range(len(agenda[i])):
                        if j == 0:
                            print("|-- Numero: ", agenda[i][j], "--|")
                        elif j == 1:
                            print("|-- Nome: ", agenda[i][j], "--|")
                        elif j == 2:
                            print("|-- E-mail: ", agenda[i][j], "--|")
                        elif j == 3:
                            print("|-- Data de Nasc.: ", agenda[i][j], "--|")
                    print("-" * 30)

            elif opcao_busca == '2':
                busca = input("Insira o nome ou telefone: ").strip()
                encontrado = False

                for i in range(len(agenda)):
                    if busca.lower() in agenda[i][1].lower() or busca in agenda[i][0]:
                        print("=== DADOS CADASTRADOS ===")
                        print("|-- Número:", agenda[i][0])
                        print("|-- Nome:", agenda[i][1])
                        print("|-- E-mail:", agenda[i][2])
                        print("|-- Data de Nasc.:", agenda[i][3])
                        encontrado = True

                if not encontrado:
                    print("Contato não encontrado!")

        elif resp1 == '3':
            busca1 = input("Insira o nome ou telefone: ").strip()
            encontrado = False

            for i in range(len(agenda)):
                if busca1.lower() == agenda[i][1].lower() or busca1 == agenda[i][0]:
                    print("=== DADOS CADASTRADOS ===")
                    print("|-- Número:", agenda[i][0])
                    print("|-- Nome:", agenda[i][1])
                    print("|-- E-mail:", agenda[i][2])
                    print("|-- Data de Nasc.:", agenda[i][3])

                    print("=== INFORME OS NOVOS DADOS ===")
                    nome = input("|-- Nome: ")

                    numero_valido = False
                    while not numero_valido:
                        numero = input("|-- Número: ")
                        if validacao.valida_telefone(numero):
                            numero_valido = True
                        else:
                            print("Telefone inválido! Tente novamente.")

                    valida_email = True
                    while valida_email:
                        email = input("|-- E-mail: ")
                        if validacao.validar_email(email):
                            print("E-mail válido!")
                            valida_email = False
                        else:
                            print("E-mail inválido! Tente novamente.")

                    valida_aniversario = True
                    while valida_aniversario:
                        aniversario = input("|-- Data de Nasc. (DD/MM/AAAA): ")
                        if validacao.valida_aniversario(aniversario):
                            print("Data de aniversário armazenada!")
                            valida_aniversario = False
                        else:
                            print("Data inválida! Tente novamente.")

                    contato = [numero, nome, email, aniversario]
                    agenda[i] = contato
                    encontrado = True
                    print("Contato editado com sucesso!")
                    break

            if not encontrado:
                print("Contato não encontrado!")

        elif resp1 == '4':
            busca2 = input("Insira o nome ou telefone: ").strip()
            encontrado = False
            for i in range(len(agenda)):
                if busca2.lower() == agenda[i][1].lower() or busca2 == agenda[i][0]:
                    print("=== DADOS CADASTRADOS ===")
                    print("|-- Número:", agenda[i][0])
                    print("|-- Nome:", agenda[i][1])
                    print("|-- E-mail:", agenda[i][2])
                    print("|-- Data de Nasc.:", agenda[i][3])

                    encontrado = True
                    confirma = input("Tecle 's' para confirmar exclusão: ")

                    if confirma.lower() == 's':
                        del agenda[i]
                        print("Contato excluído com sucesso!")
                    else:
                        print("Exclusão cancelada!")
                    break
            if not encontrado:
                print("Contato não encontrado!")

        elif resp1 == '0':
            print("Voltando ao menu anterior...")
            input("Tecle <ENTER> para continuar...")




            
