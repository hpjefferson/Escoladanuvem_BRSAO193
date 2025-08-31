# Calculadora de Salário por Horas Trabalhadas
numero_funcionario = int(input("Digite o número do funcionário: "))
horas_trabalhadas = int(input("Digite o número de horas trabalhadas: "))
valor_por_hora = float(input("Digite o valor por hora (R$): "))

salario = horas_trabalhadas * valor_por_hora

print("Número do funcionário =", numero_funcionario)
print("SALÁRIO = R$", format(salario, ".2f"))