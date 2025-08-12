import math
a=int(input("Digite o valor para a: "))
b=int(input("Digite o valor para b: "))
c=int(input("Digite o valor para c: "))
if a!= 0:
    delta=b**2-4*a*c
    if delta<0:
        print("Não existe raiz para os reais!")
    else:
        if delta==0:
            x1=(-b+math.sqrt(delta))/(2*a)
            print("A raiz da equação é ", x1)
        else:
            x1=(-b+math.sqrt(delta))/(2*a)
            x2=(-b-math.sqrt(delta))/(2*a)
            print("As raízes da equação são ", x1, x2)
else:
    print("Não é uma equação do 2º grau")