from datetime import date

# Função que calcula idade em dias
def idade_em_dias(ano_nascimento: int) -> int:
    ano_atual = date.today().year
    idade_anos = ano_atual - ano_nascimento
    return idade_anos * 365  # cálculo aproximado

# Exemplo de uso:
print("Idade em dias:", idade_em_dias(1990))