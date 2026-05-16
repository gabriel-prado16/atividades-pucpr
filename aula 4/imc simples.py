peso=float(input("digite o seu peso: "))

altura=float(input("digite a sua altura: "))

imc=(peso / altura ** 2)

if imc > 25:
    print("cuidad0, você está acima do peso ideal...")

else:
    print("tudo dentro dos conformes campeão!")

