
lista_studenteve = ["Priam", "Eri", "Reis", "Raina", "Lena"]
notat_studenteve = {
    "Priam": [8, 7, 9],
    "Eri": [6, 7, 8],
    "Reis": [7, 8, 9],
    "Raina": [9, 9, 10],
    "Lena": [6, 7, 8]
}


mesatare_studenteve = {}

for student in lista_studenteve:
    nota = notat_studenteve[student]
    mesatare = sum(nota) / len(nota)
    mesatare_studenteve[student] = round(mesatare, 2)

print(mesatare_studenteve)
