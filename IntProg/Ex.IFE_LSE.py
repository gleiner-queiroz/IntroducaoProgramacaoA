nota1=float(input("Digite a primeira nota: "))
nota2=float(input("Digite a segunda nota: "))
nota3=float(input("Digite a terceira nota: "))
nota4=float(input("Digite a quarta nota: "))
media=(nota1*2+nota2*2+nota3*3+nota4*3)/10
if media>=6:
    print("Você está aprovado!")
else:
    pf=float(input("Digie a nota da prova final: "))
    media_final=(media+pf)/2
    if media_final>=5:
        print("Você está aprovado!")
    else:
        print("Você está reprovado!")
print("Programa finalizado!")