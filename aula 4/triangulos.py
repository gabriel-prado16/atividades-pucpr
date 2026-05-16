a=float(input("digite o primeiro lado do triangulo: "))
b=float(input("digite o segundo lado do triangulo: "))
c=float(input("digite o terceiro lado do triangulo: "))

if a == b == c:
    print("triângulo equilátero!")

elif a == b or a == c or b == c:
    print("triângulo isóceles!")

else:
    print("triângulo escaleno!")