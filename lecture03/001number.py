while True: # Loop criado pra poder pedir ao usuário um valor que só termina quando ele digita um inteiro
    try: # Tente:
        x = int(input("Insira o valor de x: "))
    except ValueError: # Se der ValueError, execute:
        print("X não é um inteiro.")
    else: # Quando não houver ValueError erro, saia do loop
        break

print(f"x é {x}")