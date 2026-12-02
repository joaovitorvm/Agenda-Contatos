import validacao


agenda = [
    ["84999999999", "Fatima", "fatima@email.com", "15/01/1978"],
    ["84988888888", "Marcio", "marcio@email.com", "03/11/1982"],
    ["84977777777", "Vitor", "vitor@email.com", "19/02/2008"]
]

resp2 = ""
while resp2 != '0':
    print("""    ==== ORGANIZAR AGENDA ====
    (1) - ORDENAÇÃO ALFABÉTICA
    (2) - ANIVERSARIANTES DO MÊS
    (3) - CONTAR ANIVERSARIANTES
    (0) - VOLTAR """)

    resp2 = input("Escolha a opção desejada: ")
    
    if resp2 == '1':
        ordenar_agenda(agenda)
        print("Contatos organizados:")
        for i in range(len(agenda)):
            print("Nome:", agenda[i][1])

    elif resp2 == '2':
        mes = input("Informe o mês (01 a 12): ")
        if valida_mes(mes):
            aniversariantes = buscar_aniversariantes(agenda, mes)
            if len(aniversariantes) == 0:
                print("Nenhum aniversariante encontrado!")
            else:
                print("=== ANIVERSARIANTES ===")
                for i in range(len(aniversariantes)):
                    print("Nome:", aniversariantes[i][1])
                    print("Telefone:", aniversariantes[i][0])
        else:
            print("Mês inválido! Digite de 01 a 12.")

    elif resp2 == '3':
        mes = input("Informe o mês desejado (01 a 12): ")
        if valida_mes(mes):
            aniversariantes = buscar_aniversariantes(agenda, mes)
            quantidade = len(aniversariantes)
            print("Quantidade de aniversariantes:", quantidade)
        else:
            print("Mês inválido! Digite um mês de 01 a 12.")
