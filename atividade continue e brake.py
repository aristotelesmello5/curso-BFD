#01
'''
for i in range (1,11): 
    if i == 6:
        break
    print(i)

#02 
for i in range(1, 11):
    if i % 2 == 0:
        continue
    print(i)

#03
while i >= 1:
    print(i)
    i = i+1
    if i == 16:
        break
#04
listas = ["Arroz", "Feijao", "e", "batata"]
for nome in listas:
    if nome[0] == 'A' or nome[0] == 'a':
        continue
    print(nome)
#05
for i in range (10, 1,-1): 
        print(i) 
        i = i-1
        if i == 7:
            break

#06
i = 1
while i <= 15:
    if i % 3 == 0:
        i = i+1
        continue
    print(i)
    i = i+1
'''
#07
numeros = [10, 23, 45, 50, 11, 15, 29, 30]
for numero in numeros:
    if numero == 50:
        print(numero)
        break

#08
for i in range(20):
    while i % 2 == 0:
        i = i+1                 
        print(i)
    continue

#09
lista = ["banana", "maçã", "pera", "uva", "melancia"]       
for fruta in lista:
    if fruta == 'banana':
     print(fruta)   
     break

#10
while True:
    numero = int(input("Digite um número (0 para sair): "))
    if numero == 0:
        print("Você digitou 0. Encerrando o programa...")
        break  # interrompe o laço quando o usuário digita 0
    print(f"Você digitou: {numero}")
