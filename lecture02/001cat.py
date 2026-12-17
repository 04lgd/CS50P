def main():
    n = get_number()
    meow(n)

def get_number():
    while True:
        n = int(input("Insira o valor de n: "))
        if n > 0:
            return n

def meow(n):
    for _ in range(n):
        print("meow")

main()