#EXERCÍCIO 1051 - COM USO OBRIGATÓRIO DE IF e ELSE #

Valor_salario = float(input("Digite o valor do salário:"))

if Valor_salario <= 2000.00:
    print("Isento")
else:
    imposto = 0.0
    
    if Valor_salario <= 3000.00:
        imposto = (Valor_salario - 2000.00) * 0.08
    elif Valor_salario <= 4500.00:
        imposto = (1000.00 * 0.08) + ((Valor_salario - 3000.00) * 0.18)
    else:
        imposto = (1000.00 * 0.08) + (1500.00 * 0.18) + ((Valor_salario - 4500.00) * 0.28)

    print(f"R$ {imposto:.2f}")
