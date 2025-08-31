# Calculadora com tratamento de erros
while True:
    try:
        num1 = float(input("Digite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))
        operacao = input("Digite a operação (+, -, *, /): ")

        if operacao == "+":
            resultado = num1 + num2
        elif operacao == "-":
            resultado = num1 - num2
        elif operacao == "*":
            resultado = num1 * num2
        elif operacao == "/":
            if num2 == 0:
                raise ZeroDivisionError("Não é possível dividir por zero.")
            resultado = num1 / num2
        else:
            raise ValueError("Operação inválida.")

        print(f"Resultado: {resultado}")
        break  # encerra o programa se deu tudo certo

    except ValueError as ve:
        print("Erro:", ve)
    except ZeroDivisionError as zde:
        print("Erro:", zde)
    except Exception:
        print("Erro: Entrada inválida, tente novamente.")