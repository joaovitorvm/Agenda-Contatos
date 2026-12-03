import validacao

def menu_organizacao(agenda):
    resp2 = ""

    while resp2 != '0':

        print("""    ==== ORGANIZAR AGENDA ====
        (1) - ORDENAÇÃO ALFABÉTICA
        (2) - ANIVERSARIANTES DO MÊS
        (3) - CONTAR ANIVERSARIANTES
        (0) - VOLTAR
        """)

        resp2 = input("Escolha a opção desejada: ")

        if resp2 == '1':
            for i in range(len(agenda)):
                for j in range(i + 1, len(agenda)):
                    if agenda[i][1].lower() > agenda[j][1].lower(): #ler número e contato
                        auxiliar = agenda[i]
                        agenda[i] = agenda[j]
                        agenda[j] = auxiliar
            print("Contatos organizados!")

        elif resp2 == '2':
            mes = input("Informe o mês (01 a 12): ")
            if validacao.valida_mes(mes):
                aniversariantes = []
                for i in range(len(agenda)):
                    aniversario = agenda[i][3] #indice do aniversario 
                    if len(aniversario) == 10 and aniversario[3:5] == mes: #10 caracteres e também o mês
                        aniversariantes.append(agenda[i])
                if len(aniversariantes) == 0:
                    print("Nenhum aniversariante encontrado!")
                else:
                    print("=== ANIVERSARIANTES ===")
                    for i in range(len(aniversariantes)):
                        print("Nome:", aniversariantes[i][1])
                        print("Telefone:", aniversariantes[i][0])
            else:
                print("Mês inválido!")

        elif resp2 == '3':
            mes = input("Informe o mês desejado (01 a 12): ")
            if validacao.valida_mes(mes):
                quantidade = 0
                for i in range(len(agenda)):
                    aniversario = agenda[i][3]
                    if len(aniversario) == 10 and aniversario[3:5] == mes:
                        quantidade += 1
                print("Quantidade de aniversariantes:", quantidade)
            else:
                print("Mês inválido!")
        
        elif resp2 == '0':
            print("Voltando ao menu anterior...")
