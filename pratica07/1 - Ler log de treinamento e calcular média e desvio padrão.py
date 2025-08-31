import statistics

# Lê o arquivo de log
with open("log.txt", "r") as arquivo:
    tempos = [float(linha.strip()) for linha in arquivo if linha.strip()]

# Calcula média e desvio padrão
media = statistics.mean(tempos)
desvio = statistics.pstdev(tempos)  # desvio padrão populacional

print(f"Média do tempo de execução: {media:.2f} segundos")
print(f"Desvio padrão: {desvio:.2f} segundos")
