def main():

    nome = input("Qual seu nome? ")

    idade = int(input("Insira sua idade: "))

    dia = input("Que dia da semana é hoje? ")

    preco_final = preco(idade, dia)
    preco_final = f"{preco_final:.2f}".replace(".",",")

    if preco_final is None:
        print("Idade inválida. Tente novamente.")
    else:
        print(f"Olá, {nome}! Seu ingresso custa R$ {preco_final}")

def preco(idade, dia):

    dia = dia.strip().capitalize()

    if idade < 0:
        return None
    elif idade< 6:
        return 0
    elif 12 >= idade >= 6 or idade >= 60:
        if dia == "Quarta":
            return 20*0.8
        else:
            return 20
    else:
        if dia == "Quarta":
            return 40*0.8
        else:
            return 40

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