def main():
    x = (int(input("Valor que você deseja verificar se é par ou ímpar: ")))
    
    if paridade(x):
        print(f"{x} é par")
    else:
        print(f"{x} é impar")

def paridade(x):
    return True if x % 2 == 0 else False
    # return x % 2 == 0
        
main()
