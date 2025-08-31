import requests

moeda = input("Digite o código da moeda (ex: USD, EUR, GBP): ").upper()
url = f"https://economia.awesomeapi.com.br/json/last/{moeda}-BRL"

response = requests.get(url)

if response.status_code == 200:
    dados = response.json()
    chave = f"{moeda}BRL"

    if chave in dados:
        cotacao = dados[chave]
        print("=== Cotação Atual ===")
        print("Moeda:", moeda, "/ BRL")
        print("Valor Atual:", cotacao["bid"])
        print("Máximo:", cotacao["high"])
        print("Mínimo:", cotacao["low"])
        print("Data e Hora:", cotacao["create_date"])
    else:
        print("Moeda não encontrada.")
else:
    print("Erro ao consultar a API.")