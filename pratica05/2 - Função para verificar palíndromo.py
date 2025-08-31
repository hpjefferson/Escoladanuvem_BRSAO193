# Função que verifica se uma palavra ou frase é palíndromo
def eh_palindromo(texto: str) -> str:
    texto_limpo = ''.join(c.lower() for c in texto if c.isalnum())
    return "Sim" if texto_limpo == texto_limpo[::-1] else "Não"

# Exemplo de uso:
print(eh_palindromo("Ame a ema"))   # Sim
print(eh_palindromo("Python"))      # Não