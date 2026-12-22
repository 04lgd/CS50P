import sys

# sys.argv é uma lista que armazena todos os argumentos recebidos pelo programa na hora em que ele é executado, com cada palavra se tornando um argumento dentro da lista, e para passar mais de uma palavra, elas precisam estar entre parênteses

if len(sys.argv) < 2:
    print("Poucos argumentos")
elif len(sys.argv) > 2:
    print("Muitos argumentos")
else:
    print("Olá, meu nome é", sys.argv[1])