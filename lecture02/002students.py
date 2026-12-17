students = [ # Inicia uma lista
    {"Nome": "Laura", "Nota": 9, "Situação_Final": "A"}, # Dicionário 01
    {"Nome": "Ana", "Nota": 5, "Situação_Final": "D"}, # Dicionário 02
    {"Nome": "Joao", "Nota": 8, "Situação_Final": "B"}, # Dicionário 03
    {"Nome": "José", "Nota": 7, "Situação_Final": "C"} # Dicionário 04
]

for student in students:
    print(student["Nome"], student["Nota"], student["Situação_Final"], sep=", ")
