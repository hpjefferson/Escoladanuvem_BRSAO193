import requests

cep = input("Digite o CEP (somente números): ")

url = f"https://viacep.com.br/ws/{cep}/json/"
response = requests.get(url)

if response.status_code == 200:
    dados = response.json()
    if "erro" not in dados:
        print("=== Endereço Encontrado ===")
        print("Logradouro:", dados["logradouro"])
        print("Bairro:", dados["bairro"])
        print("Cidade:", dados["localidade"])
        print("Estado:", dados["uf"])
    else:
        print("CEP inválido.")
else:
    print("Erro na consulta do CEP.")