import math
print("Programa para calcular as raízes de uma equação do segundo grau")
a=int(input("Digite o valor de a: "))
b=int(input("Digite o valor de b: "))
c=int(input("Digite o valro de c: "))
if a==0:
    print("Não é uma equação do segundo grau.")
else:
    delta = b**2 - 4*a*c
    if delta < 0:
        print("Não existem raízes reais.")
    else:
        if delta == 0:
            raiz = -b / (2 * a)
            print("A raiz é:", raiz)
        else:
            raiz1 = (-b + math.sqrt(delta)) / (2 * a)
            raiz2 = (-b - math.sqrt(delta)) / (2 * a)
            print("As raízes são:",raiz1, "e", raiz2)