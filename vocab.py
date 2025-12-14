
# app Vocabulário

dicionário = {}

def save_dicionario():
    with open("dicionario.txt", "a", encoding="utf-8") as arquivo:
            for chave, valor in dicionário.items():
                arquivo.write(f"{chave}: {valor}\n")  # Escreve cada par chave-valor em uma linha
    

def show_palavra():
    print(dicionário)
    print("deseja encerrar o programa e salvar?")
    if input().lower() == "sim":
        save_dicionario()
        return False

def add_palavra():
    print ("Digite uma palavra")
    palavra = str(input());
    print ("Digite seu significado")
    significado = str(input())

    dicionário[palavra] = significado

    print("deseja encerrar o programa e salvar?")
    if input().lower() == "sim":
        save_dicionario()
        return False
    
    
    



while True:

    print("O que deseja fazer?")
    print ("Adicionar ou Mostrar ?")
    escolha =input()
    match escolha.lower():
        case "adicionar":
           if not add_palavra():
               break
        
        case "mostrar":
            if not show_palavra():
                break



    




