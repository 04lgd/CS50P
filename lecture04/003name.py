import sys

# sys.argv é uma lista que armazena todos os argumentos recebidos pelo programa na hora em que ele é executado, com cada palavra se tornando um argumento dentro da lista, e para passar mais de uma palavra, elas precisam estar entre parênteses

# 01 Verificando quantidade de argumentos: sys.exit sai do programa após exibir a mensagem em caso de erro na qnt. de argumentos
if len(sys.argv) < 2:
    sys.exit("Poucos argumentos")
    
for arg in sys.argv:
    print("Olá, meu nome é", arg)