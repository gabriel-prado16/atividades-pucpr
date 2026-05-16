idade=int(input("nadador, digite a sua idade: "))

if 5 <= idade  <= 7:
    print("Infantil A")

elif 8 <= idade  <= 10:
    print("Infantil B")

elif 11 <= idade  <= 13:
    print("Juvenil A")

elif 14 <= idade  <= 17:
    print("Juvenil B")

elif idade  >= 18:
    print("Adulto")

else:
    print("Você ainda não tem a idade permitida para iniciar no nado :/")