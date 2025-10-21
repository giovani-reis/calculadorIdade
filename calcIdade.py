import os
from datetime import date
import time

while True:
    print("Calculador de idade\n")

    hoje = date.today()
    diaH = hoje.day
    mesH = hoje.month
    anoH = hoje.year


    while True:
        try:

            dia = int(input("Digite o DIA de nascimento: "))

            if dia > 31 or dia < 1:
                os.system("cls")
                raise ValueError
            break

        except ValueError:
            os.system("cls")
            print(f"Digite apenas números inteiros entre 1 e 31!")


    os.system("cls")
    print(f"Digite o DIA de nascimento: {dia}")


    while True:
        try:

            mes = int(input("Digite o MÊS: "))
            
            if mes<1 or mes>12:
                os.system("cls")
                raise ValueError
            
            break
        except ValueError:
            os.system("cls")
            print(f"Digite apenas números inteiros entre 1 e 12")

    os.system("cls")
    print(f"Digite o DIA de nascimento: {dia}")
    print(f"Digite o MÊS: {mes}")


    while True:
        try:
            ano = int(input("Digite o ANO: "))

            if ano > anoH:
                raise ValueError
            break
        except ValueError:
            os.system('cls')
            print(f"Digite o DIA de nascimento: {dia}")
            print(f"Digite o MÊS: {mes}\n")

            print(f"Digite um número inteiro menor ou igual a {anoH}")

    os.system('cls')
    if (mes == mesH and dia > diaH) or (mes > mesH):
        idade = (anoH - ano) -1
        print(f"Você tem {idade} anos!\n")
    else:
        idade = anoH - ano
        print(f"Você tem {idade} anos!\n")

        if mes==mesH and dia==diaH:
            print("Parbéns, é o seu aniversário!")


    if dia < 10:
        diaStr = str(dia)
        dia = "0"+diaStr

    if mes <10:
        mesStr = str(mes)
        mes = "0"+mesStr

    print(f"Data de nascimento: {dia}/{mes}/{ano}\nData de hoje: {diaH}/{mesH}/{anoH}")

    reset = input("\nPara continuar digite 1\nPara encerrar, digite qualquer outra tecla: ")
    if reset == '1':
        print("Reiniciando...")
        time.sleep(1)
        os.system('cls')
    else:
        break