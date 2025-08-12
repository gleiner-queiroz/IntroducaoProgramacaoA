#Entrada dos valores

a = int(input("Digite um valor para a: "))
b = int(input("Digite um valor para b: "))
c = int(input("Digite um valor para c: "))

#Estrutura de comparações

if a>b:
    if b>c:
        print (a, b, c)
    else:
        if a>c:
            print (a, c, b)
        else:
            print (c, a, b)
else:
    if b>c:
        if (a>c):
            print (b, a, c)
        else:
            print (b, c, a)
    else:
        print(c, b, a)
        
