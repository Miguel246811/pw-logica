num1 = float(input("Preimeiro Número: "))
opracao = input("Operação (+, -, *, /):")
num2 = float(input("Segundo Número: "))

match operacao:
    case "+":
        print(f"Resultado: {num1 + num2}")
    case "-":
        print(f"Resultado: {num1 - num2}")
    case "*":
        print(f"Resultado: {num1 * num2}")
    case "/":
        if num2 != 0:
            print(f"Resultado: {num1 / num2}")
        else:
            print("Erro de divisão por zero")

    case _:
        print("Operação inválida!")