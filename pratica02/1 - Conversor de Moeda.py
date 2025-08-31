# Conversor de Moeda
valor_reais = 100.00
taxa_dolar = 5.60
taxa_euro = 6.60

valor_dolares = valor_reais / taxa_dolar
valor_euros = valor_reais / taxa_euro

print("Valor em Reais: R$", round(valor_reais, 2))
print("Em Dólares: US$", round(valor_dolares, 2))
print("Em Euros: €", round(valor_euros, 2))