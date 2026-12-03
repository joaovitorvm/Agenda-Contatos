import validacao
import gerencia
import organizar
import emergencia

agenda = []
favoritos = []
emergencias = []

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
        gerencia.menu_gerenciar(agenda)

    elif resp == "2":
        organizar.menu_organizacao(agenda)

    elif resp == "3":
        emergencia.menu_emergencias(agenda, emergencias)

    elif resp == "0":
        print("Encerrando a agenda...")
        break

    else:
        input("Opção inválida! Aperte (ENTER) para retornar ao menu principal...")
