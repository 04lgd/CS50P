try: # Tente:
    x = int(input("Insira o valor de x: "))
except ValueError: # Se der ValueError, execute:
    print("X não é um inteiro.")
else: # Se não der nenhum erro, execute:
    print(f"x é {x}")