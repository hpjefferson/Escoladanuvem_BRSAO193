import json

# Dados da pessoa
pessoa = {
    "nome": "João",
    "idade": 28,
    "cidade": "Curitiba"
}

# Escrever em JSON
with open("pessoa.json", "w", encoding="utf-8") as arquivo:
    json.dump(pessoa, arquivo, indent=4, ensure_ascii=False)

print("Arquivo pessoa.json criado com sucesso!")

# Ler do JSON
with open("pessoa.json", "r", encoding="utf-8") as arquivo:
    dados = json.load(arquivo)
    print("=== Dados Lidos ===")
    print(f"Nome: {dados['nome']}")
    print(f"Idade: {dados['idade']}")
    print(f"Cidade: {dados['cidade']}")