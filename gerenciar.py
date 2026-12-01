import validacao

agenda = [
    ["84999999999", "Ana", "ana@email.com", "12/05/2004"],
    ["84988888888", "Carlos", "carlos@email.com", "03/11/2003"],
    ["84977777777", "Maria", "maria@email.com", "20/08/2005"]
]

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
        #validacao.limpar()   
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
                print() # comando utilizado para dar cor, no terminal, negrito e cor primeiro numero, negrito ou italico, segundo cor, a letra fecha para a execução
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
                print("A Data que ter exatamente 10 caracteres no total (Ex: 00/00/0000)")
                aniversario = input("|-- Data de Nasc. (DD/MM/AAAA): ")
                if validacao.valida_aniversario(aniversario):
                    print(" \033[1;32m Data de aniversário armazenada! \033[m ")
                    valida_aniversario = False
                else:
                    print("Erro: Digite apenas números para dia, mês e ano!")

        contato = [telefone,nome, email, aniversario]
        agenda.append(contato)
        print("Contato cadastrado com sucesso!")

        agenda.append([numero, nome, email, aniversario])

    elif resp1 == '2':
        #validacao.limpar()   
        print(" === BUSCAR / LISTAR CONTATOS ===")
        opcao_busca = input("(1) LISTAR TODOS| (2) BUSCAR POR NOME OU TELEFONE : ")
        print()
        if opcao_busca == '1':
            # PERCURSO COM LAÇO DUPLO NA MATRIZ 
            for i in range(len(agenda)):
                print(f" \033[1;35m Contato {i + 1}: \033[m ")
                for j in range(len(agenda[i])): #AQUI ACONTECE A FAMOSA  MATRIZ, PORQUE FAZ COM QUE LINHA E COLUNA, SEJAM MOSTRADAS
                    if j == 0:
                        print("|-- Numero: ", agenda[i][j], "--|") #indices
                    elif j == 1:
                        print("|-- Nome: ", agenda[i][j], "--|")
                    elif j == 2:
                        print("|-- E-mail: ", agenda[i][j], "--|")
                    elif j == 3:
                        print("|-- Data de Nasc.: ", agenda[i][j], "--|")
                print("-" * 30)
        elif opcao_busca == '2':
            nome_busca = input("Insira o nome do cliente para pesquisar: ")
            print()
            if nome_busca in nome:
                pos = nome.index(nome_busca)  # Pega a posição exata do nome
                print(" \033[1;35m Dados cadastrados: \033[m ")
                print("|-- Numero: ", agenda[pos][0], "--|")
                print("|-- Nome: ", agenda[pos][1], "--|")
                print("|-- E-mail: ", agenda[pos][2], "--|")
                print("|-- Data de Nasc.: ", agenda[pos][3], "--|")
                print()
            else:
                print(f" \033[1;31m {'Contato não encontrado!'} \033[m ")

            