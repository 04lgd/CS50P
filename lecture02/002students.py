# Dicionários usam {} e listas usam []

students = {
    "Laura": 9, 
    "Ana": 5, 
    "Joao": 8, 
    "José": 7
}

print(students["Laura"]) # O nome é a chave (key) e o valor retornado é a nota (value)

# Iterar sob dicionários e passar somente um argumento faz com que sejam printadas somentes as chaves
for student in students:
    print(student)

print("------------")

# Para poder printar tanto as chaves quanto os valores:

for student in students:
    print(student, students[student], sep = ", ")