nota = int(input("Insira a nota do aluno: "))

if nota >= 90:
    print("Nota Final: A")
elif nota >= 80:
    print("Nota Final: B")
elif nota >= 70:
    print("Nota Final: C")
elif nota >= 60:
    print("Nota Final: D")
else:
    print("Nota Final: F")