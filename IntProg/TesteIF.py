nota1=float(input("Digite a primeira nota: "))
nota2=float(input("Digite a segunda nota: "))
nota3=float(input("Digite a terceira nota: "))
nota4=float(input("Digite a quarta nota: "))
media=(nota1*2+nota2*2+nota3*3+nota4*3)/10
#pf=0
if media >=6:
    print("Aprovado")
else:
    pf=float(input("Digite a nota da prova final: "))
    if ((pf+media)/2)>=5:
        print("Aprovado")
    else:
        print("Reprovado")