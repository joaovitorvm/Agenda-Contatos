def valida_telefone(telefone):
    if len(telefone) == 11 and telefone.isdigit():
        return True   
    else:
        return False 
    

def validar_email(email):
    email = email.strip()  # Remove espaços sobrando no início e no fim

    if "@" in email and "." in email and " " not in email:
        return True
    else:
        return False
    
def valida_aniversario(aniversario):
    if "/" in aniversario:
        print("Data de aniversario armazenada!")
        return True
    else:
        return False

def valida_mes(mes):
    mes = mes.strip()
    meses_validos = ["01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12"]
    if mes in meses_validos:
        return True
    else:
        return False
