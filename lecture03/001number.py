def main():
    x = get_int("Insira o valor de x: ")
    print(f"x é {x}")

def get_int(prompt):
    while True: # Loop criado pra poder pedir ao usuário um valor que só termina quando ele digita um inteiro
        try: # Tente:
            return int(input(prompt))
        except ValueError: # Se der ValueError, execute:
            pass # Ao invés de printar uma mensagem na tela, apenas permanece no loop enquanto não for digitado um inteiro

main()