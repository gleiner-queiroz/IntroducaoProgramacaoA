num1=int(input("Digite o primeiro número: "))
num2=int(input("Digite o segundo número: "))
num3=int(input("Digite o terceiro número: "))
if num1>=num2:
    if num2>=num3:
        print("A ordem decrescente é:", num1, num2, num3)
    else:
        if num1 >=num3:
            print("A ordem decrescente é:", num1, num3, num2)
        else:
            print("A ordem decrescente é:", num3, num1, num2)
else:
    if num2>num3:
        if num1>=num3:
            print("A ordem decrescente é:", num2, num1, num3)
        else:
            print("A ordem decrescente é:", num2, num3, num1)
    else:
        print("A ordem decrescente é:", num3, num2, num1)