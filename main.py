import validacao

agenda = []
contatos_favoritos = []
contatos_emergencia = []

while True:
    print("""- AGENDA DE CONTATOS -

        (1) - GERENCIAR CONTATOS
        (2) - ORGANIZAR AGENDA
        (3) - LISTAS AUXILIARES
        (0) - SAIR
    """)
    print()
    resp = input("Selecione uma das opções: ")
    print()
    
    
    if resp == "1":
            print("Cadastro de contato")

    elif resp == "2":
            print("Busca por nome")

    elif resp == "3":
            print("Edição de contato")

    elif resp == "4":
            print("Exclusão de contato")

    elif resp == "5":
            print("Validação de telefone")

    elif resp == "6":
            print("Listagem de contatos")

    elif resp == "7":
            print("Ordenação alfabética")

    elif resp == "8":
            print("Aniversariantes do mês")

    elif resp == "0":
            print("Encerrando a agenda...")

    else:
            input("Aperte (ENTER) para retornar ao menu principal...")
        
    break