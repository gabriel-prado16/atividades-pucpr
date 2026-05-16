temperatura=float(input("digite uma temperatura qualquer em graus Celsius: "))

x = input("deseja converter para kelvin ou fahrenheit? digite -> (k/f): ").upper()

if x == "F":
    conta= (temperatura * 1.8 + 32)
    print(f"{temperatura} em Fahrenheit é {conta}")

elif x == "K":
    conta= (temperatura + 273.15)
    print(f"{temperatura} em Kelvin é {conta}")

else:
    print("inválido, por favor apenas digite fahrenheit ou kelvin.")
