def aumento(sal1):
    return sal1 * 0.15

def total(sal2):
    return sal2 + sal3

sal1 = float(input("Digte seu salário: R$"))

print(f"\nSeu salário é de: R$ {aumento(sal1) + sal1:.2f}")