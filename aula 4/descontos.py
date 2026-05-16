valor=float(input("digite o valor da sua compra: "))
if valor < 100 :
    desc=(valor * 0.10)
    print(f"o valor final pago com desconto de 10 % foi de: {desc}")
else:
    print(f"o valor pago foi de {valor}, nas compras acima de 100 reais temos 10% de desconto!!!")