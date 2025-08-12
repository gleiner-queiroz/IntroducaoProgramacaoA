total_eleitores = int(input("Digite o total de eleitores: "))
votos_brancos = int(input("Digite o total de votos brancos: "))
votos_nulos = int(input("Digite o total de votos nulos: "))
votos_validos = total_eleitores - (votos_brancos + votos_nulos)
porcentagem_brancos = (votos_brancos / total_eleitores) * 100
porcentagem_nulos = (votos_nulos / total_eleitores) * 100
porcentagem_validos = (votos_validos / total_eleitores) * 100
print ("O total de eleitores é:", total_eleitores)
print ("O percentual de votos brancos é:", porcentagem_brancos, "%")
print ("O percentual de votos nulos é:", porcentagem_nulos, "%")
