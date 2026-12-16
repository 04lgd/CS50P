# Pede o nome do usuário, remove os espaços em brando do input e transforma todas as primeiras letras das Strings em letras maiúsculas
name = input("Qual seu nome? ").strip().title()

# Dividindo o nome composto do usuário em primeiro e segundo nome

primeiro, segundo = name.split(" ")

# Formas de dizer "Oi" para o usuário
#1
print("hello, ", end = "")
print(name)
#2
print("hello, " + name)
#3
print("hello, ", name, sep = "")
#4
print(f"hello, {name}")
#5
print(f"hello, {primeiro}")

# Usando "" de forma literal

print('Hello, "friend"')
print("Hello, \"friend\"")