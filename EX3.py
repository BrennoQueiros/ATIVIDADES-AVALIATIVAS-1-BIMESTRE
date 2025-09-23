# EXERCICIO 1065 -  COM USO DE OBRIGATORIO DE DE IF E RANGE

Numeros_pares = 0

for i in range(5):
    num = int(input())
    if num % 2 == 0:
        Numeros_pares += 1

print(f"{Numeros_pares} valores pares")
