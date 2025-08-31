# Função que calcula a gorjeta
def calcular_gorjeta(valor_conta: float, porcentagem_gorjeta: float) -> float:
    return valor_conta * (porcentagem_gorjeta / 100)

# Exemplo de uso:
conta = 200.00
gorjeta = calcular_gorjeta(conta, 15)
print(f"Gorjeta: R$ {gorjeta:.2f}")