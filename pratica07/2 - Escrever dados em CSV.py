import csv

# Dados de exemplo
dados = [
    {"Nome": "Ana", "Idade": 25, "Cidade": "São Paulo"},
    {"Nome": "Carlos", "Idade": 30, "Cidade": "Rio de Janeiro"},
    {"Nome": "Mariana", "Idade": 22, "Cidade": "Belo Horizonte"}
]

# Escrevendo no CSV
with open("pessoas.csv", "w", newline="", encoding="utf-8") as arquivo:
    colunas = ["Nome", "Idade", "Cidade"]
    escritor = csv.DictWriter(arquivo, fieldnames=colunas)
    escritor.writeheader()
    escritor.writerows(dados)

print("Arquivo pessoas.csv criado com sucesso!")