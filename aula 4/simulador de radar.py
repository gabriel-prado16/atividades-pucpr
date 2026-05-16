vel=int(input("qual a velocidade do carro? (em KM): "))

if vel > 80:
    excesso= (vel - 80)
    multa= (excesso * 7)
    print(f"sua multa é de R${multa}")

else:
    print("boa viagem !!!")