num1 = float(input("Digite o num1: "))
num2 = float(input("Digite o num2: "))

soma = num1 + num2
sunbtração = num1 - num2
multiplicação = num1 * num2
print(f"\nSoma: {soma}")
print(f"\nSubtração: {subtração}")
print(f"\nMultiplicação: {multiplicação}")

if num2 != 0:
    divisao = num1 / num2
    print(f"Divisão: {divisao}")
else:
    print("Divisão: Não é possível dividir por zero.")
