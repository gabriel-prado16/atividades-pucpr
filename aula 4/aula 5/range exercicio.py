for i in range(2):
    n1=float(input("digite a primeira nota do aluno: "))
    n2=float(input("digite a segunda nota do aluno: "))
    n3=float(input("digite a terceira nota do aluno: "))
    n4=float(input("digite a quarta nota do aluno: "))

    ma = (n1 + n2 + n3 + n4) /4

    print(f"Média Anual = {ma:.2f}")

    if ma >= 7:
        print("Aluno Aprovado!\n")
    else:
        print("Aluno Reprovado!\n")