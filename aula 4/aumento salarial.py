x=float(input("digite o seu salário: "))

if x > 1621:
    aumento=(x * 0.10)
    soma=(x + aumento)
    print(f"seu novo salário é {soma}")
else:
    aumento=(x * 0.15)
    soma=(x + aumento)
    print(f"seu novo salário é {soma}")