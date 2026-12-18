def main():
    alunos = []
    acima_de_seis = 0

    print("---- Iniciando cadastro de alunos! ----")
    print("Digite \"FIM\" ou \"fim\" no lugar do nome caso queira encerrar o cadastro")

    while True:
        nome = input("Insira o nome do aluno: ")

        nome = nome.strip().capitalize()

        while len(nome) <= 0:
            nome = input("Nome inválido. Insira novamente o nome do aluno: ")
            nome = nome.strip().capitalize()
        
        if nome == "Fim":
            break

        nota = float(input("Insira a nota do aluno: "))

        while nota < 0 or nota > 10:
            print("Nota fora do intervalo aceito. Digite um valor de 0 a 10.")
            nota = float(input("Insira a nota do aluno novamente: "))

        if nota >= 6:
            acima_de_seis += 1
        
        aluno_temporario = {"Nome": nome, "Nota": nota, "Conceito": conceito(nota)}

        alunos.append(aluno_temporario)

    if len(alunos) > 0:

        imprimir(alunos)

        print("Média dos alunos:", formatar(media(alunos)))
    
        melhor_aluno = melhor(alunos)
        nota_melhor = formatar(melhor_aluno["Nota"])
        print(f"Melhor aluno: {melhor_aluno['Nome']}, {nota_melhor} ({melhor_aluno['Conceito']}).")

        print("Quantidade de alunos com nota maior ou igual a 6 pontos:", acima_de_seis)
    else:
        print("Nenhum aluno cadastrado.")

def conceito(nota):

    if nota >= 9:
        return "A"
    elif nota >= 8:
        return "B"
    elif nota >= 7:
        return "C"
    elif nota >= 6:
        return "D"
    else:
        return "F"

def media(alunos):

    if len(alunos) == 0:
        return None
    else:

        media_final = 0

        for aluno in alunos:
            media_final += aluno["Nota"]

        media_final = media_final/len(alunos)

        return media_final

def melhor(alunos):

    if len(alunos) == 0:
        return None
    else:
        nota = -1

        for aluno in alunos:
            if aluno["Nota"] > nota:
                nota = aluno["Nota"]
                melhor_aluno = aluno

        return melhor_aluno
        
def imprimir(alunos):

    if len(alunos) == 0:
        print("Nenhum aluno cadastrado.")
    else:
        print("--- Lista dos alunos ---")
        i = 1

        for aluno in alunos:
            nota = formatar(aluno["Nota"])

            print(i, ". ", aluno["Nome"], ": ", nota, " (", aluno["Conceito"], ")", sep = "")
            i += 1
        
        print("--- Fim da Lista ---")

def formatar(nota):

    return f"{nota:.2f}".replace(".", ",")

assert conceito(10) == "A"
assert conceito(9) == "A"
assert conceito(8.99) == "B"
assert conceito(8) == "B"
assert conceito(7) == "C"
assert conceito(6) == "D"
assert conceito(5.99) == "F"
assert conceito(0) == "F"
assert formatar(9.5) == "9,50"
assert formatar(7) == "7,00"

turma = [{"Nome": "Ana", "Nota": 8}, {"Nome": "Bia", "Nota": 6}]
assert media(turma) == 7
assert media([]) is None
assert melhor(turma)["Nome"] == "Ana"
assert melhor([{"Nome": "Ana", "Nota": 8}, {"Nome": "Bia", "Nota": 8}])["Nome"] == "Ana"
assert melhor([]) is None

main()