# É necessário fazer o casting das variáveis com int() para poder usa-las como INT, pois são lidas como STRING pelo input
x = int(input("Digite o valor de x: "))
y = int(input("Digite o valor de y: "))

print("x + y =", x + y)

a = float(input("Digite o valor de a: "))
b = float(input("Digite o valor de b: "))

c = a - b

print("a - b =", c)

# Arredondando c
c = round(c) 
print("a - b =", c)

# Formatando c
print(f"a - b = {c:,}")

e = float(input("Digite o valor de e: "))
f = float(input("Digite o valor de f: "))

g = e / f

print(g)

# Formatando c de duas formas diferentes, mas chegando no mesmo resultado

print(f"{g:.2f}")

g = round(g, 2)

print(g)