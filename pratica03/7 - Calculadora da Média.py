# Calculadora da Média
N1, N2, N3, N4 = map(float, input("Digite as 4 notas separadas por espaço: ").split())

media = (N1*2 + N2*3 + N3*4 + N4*1) / 10
print("Media: %.1f" % media)

if media >= 7.0:
    print("Aluno aprovado.")
elif media < 5.0:
    print("Aluno reprovado.")
else:
    print("Aluno em exame.")
    exame = float(input("Digite a nota do exame: "))
    print("Nota do exame: %.1f" % exame)
    
    media_final = (media + exame) / 2
    if media_final >= 5.0:
        print("Aluno aprovado.")
    else:
        print("Aluno reprovado.")
    print("Media final: %.1f" % media_final)