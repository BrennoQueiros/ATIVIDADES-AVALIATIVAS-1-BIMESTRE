#EXERCICIO  1061 - SEM O USO DE IF E ELSE
# ENTRADA DO CÓDIGO # 
Primeiro_dia = int(input().split()[1])
hora_inicio, minuto_inicio, segundo_inicio = map(int, input().split(" : "))

Ultimo_dia = int(input().split()[1])
hora_fim, minuto_fim, segundo_fim = map(int, input().split(" : "))

#Conversão para segundos! 

inicio = Primeiro_dia * 86400 + hora_inicio * 3600 + minuto_inicio * 60 + segundo_inicio
fim = Ultimo_dia * 86400 + hora_fim * 3600 + minuto_fim * 60 + segundo_fim

# DURAÇÃO DOS SEGUNDOS
Duracao = fim - inicio

# CONVERSÃO DE VOLTA
dias = Duracao // 86400
Duracao = Duracao % 86400
horas = Duracao // 3600
Duracao = Duracao % 3600
minutos = Duracao // 60
segundos = Duracao % 60

# RESULTADO FINAL / SAÍDA
print(f"{dias} dia(s)")
print(f"{horas} hora(s)")
print(f"{minutos} minuto(s)")
print(f"{segundos} segundo(s)")
