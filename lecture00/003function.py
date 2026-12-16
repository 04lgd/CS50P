def main():
    name = input("Qual seu nome? ")
    hello(name)

def hello(to = "world"): # world é default em caso de o usuário não passar nenhum valor pro parâmetro to
    print("hello,", to)

main()