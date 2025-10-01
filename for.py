'''
#01
for i in range (1,11):
    print(i)

#02
for i in range (1, 11):
    i = 2*i
    print(i)
    
#03
for i in range (6):
    print(f"5 x {i} = {5*i}")
    
#04
number = int(input("Me informe um número:" ))
i = 10
for i in range (11):
    print(f"{number} x {i} = {number*i}")

#05
soma = 0
for i in range (1, 101):
    print(i)
    soma += i
print(f"A soma dos números de 1 a 100 é: {soma}")

#06
for i in "palavra":
    print (i)
    
#07
vogais = "aeiou"
frase = input("Digite uma frase: ")
for i in frase:
    if i in vogais:
        print(i)
        
#08

    
#09
i = 0.0
for i in range(10):
    num = float(input(f"Digite o {i+1}º número: "))
    i += num
media = i / 10
print("Média =", media)

#10

n = int(input("Digite um número inteiro não negativo: "))
fatorial = 1
for i in range(1, n + 1):
    fatorial *= i
print(f"{n}! = {fatorial}")
'''
#11

frase = input("Digite uma frase: ")
ch = 0
for i in frase:
    if i == " ":
        ch += 1
        print("Essa frase contém espaços em branco.", ch)