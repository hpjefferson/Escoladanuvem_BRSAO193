import random
import string

# Programa para gerar senha aleatória
tamanho = int(input("Digite a quantidade de caracteres da senha: "))

# Conjunto de caracteres: letras, dígitos e símbolos
caracteres = string.ascii_letters + string.digits + string.punctuation

senha = ''.join(random.choice(caracteres) for _ in range(tamanho))
print("Senha gerada:", senha)