#EXERCICIO 1072 - Utilização de um conjunto de IF e ELSE e RANGE #

N = int(input("Digite:"))  
in_dentro = 0
out_fora = 0

for i in range(N):
    x = int(input())
    if 10 <= x <= 20:
        in_dentro += 1
    else:
        out_fora += 1

print(f"{in_dentro} in")
print(f"{out_fora} out")
