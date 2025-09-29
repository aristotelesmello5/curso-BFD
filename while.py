

#01
i = 1
while i <= 10:
    print(i)
    i += 1  # Incrementa 1 a cada repetição

#02
i = 10
while i >= 1:
    print(i)
    i -= 1  # Decrementa 1 a cada repetição

#03

i = 0
while i <= 20:
    print(i)
    i += 2  # Vai de 2 em 2, então só imprime pares

#04
i = 1
while i < 20:
    print(i)
    i += 2  # Vai de 2 em 2, começando do 1, então só pega ímpares

#05
num = int(input("Digite um número: "))
i = 1
while i <= num:
    print(i)
    i= i + 1

#06
word = input("Digite uma palavra: ")
i = 0
while i < 5:
    print(word)
    i += 1

#07
i = 1
while i <= 10:
    print(f"2 x {i} = {2*i}")
    i = i + 1

#08
cal = int(input("Me informe o número: "))
i = 0
while i <= 10:
    print(f"{cal} x {i} = {i*cal}")
    i = i + 1

#09
i = 0
name = input(f"Digite o nome {i+1}: ")
while i < 5:
    print("Nome recebido:", name)
    i += 1

#10

n1 = int(input("Qual o 1º número? "))
n2 = int(input("Qual o 2º número? "))
n3 = int(input("Qual o 3º número? "))
n4 = int(input("Qual o 4º número? "))
n5 = int(input("Qual o 5º número? "))
i = 0
while i < 0:
    print(f"A soma de todos os números são: {n1+n2+n3+n4+n5}")


