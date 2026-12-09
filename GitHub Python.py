nota1 = float(input("Digite a 1ª Nota: "))
nota2 = float(input("Digite a 2ª Nota: "))
nota3 = float(input("Digite a 3ª Nota: "))

media = (nota1 + nota2 + nota3) / 3

if media >= 6:
    print("Aprovado")

elif media >= 4:
    print("Recuperação")

else:
    print("Reprovado")