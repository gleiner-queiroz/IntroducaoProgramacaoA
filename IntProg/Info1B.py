preco = float(input("Digite o preço: "))
if preco >= 100:
    desconto = preco * 0.1
    preco_final = preco - desconto
print("Preço final: ", preco_final)
else:
    print("Sem desconto")