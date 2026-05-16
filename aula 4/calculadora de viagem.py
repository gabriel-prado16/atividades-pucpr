dist=float(input("qual a distância em KM que deseja percorrer?: "))

if dist < 200:
    valor=(dist * 0.50)
    print(f"o preço da sua viagem ficou em R${valor}")
else:
    valor=(dist * 0.45)
    print(f"o preço da sua viagem ficou em R${valor}")