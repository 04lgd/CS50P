def main():

    nome = input("Qual seu nome? ")

    idade = get_idade()

    dia = input("Que dia da semana é hoje? ")

    preco_final = preco(idade, dia)
    
    if preco_final is None:
        print("Idade inválida. Tente novamente.")
    else:
        preco_final = f"{preco_final:.2f}".replace(".",",")
        print(f"Olá, {nome}! Seu ingresso custa R$ {preco_final}")
    
def preco(idade, dia):

    dia = dia.strip().capitalize()
    valor = 0

    if idade < 0 or idade > 129:
        return None
    elif idade < 6:
        return 0
    elif 12 >= idade >= 6 or idade >= 60:
        valor = 20
    else:
        valor = 40

    if dia == "Quarta":
        return desconto(valor)
    else:
        return valor

def get_idade():
    
    while(True):
        x = int(input("Insira sua idade: "))

        if x >= 0 and x <= 129:
            return x
        else:
            print("Idade inválida. Tente novamente.")

def desconto(valor):
    x = valor*0.8
    return x

assert preco(4, "sábado") == 0
assert preco(6, "segunda") == 20
assert preco(12, "domingo") == 20
assert preco(13, "sexta") == 40
assert preco(59, "sábado") == 40
assert preco(60, "terça") == 20
assert preco(30, "quarta") == 32
assert preco(8, "quarta") == 16
assert preco(5, "quarta") == 0
assert preco(60, " QUARTA ") == 16
assert preco(-1, "sexta") is None

main()