nome = input("Qual seu nome? ")
print(f"seu nome é {nome}")
idade = input("Qual sua idade? ")

# Exercício 1 - Área do retângulo
# deve pedir ao usuário as medidas da base e altura e retornar a área

base = float(input("Qual é o comprimento da base? "))
altura = float(input("Qual é o comprimento da altura? "))
area = base * altura
print(f"A área do retângulo é {area}")
#

# Condicionais
a = 33
b = 100
if b > a:
    print("b é maior que a")
else:
    print("b não é maior que a")

a = int(input("insira um numero: "))
b = 100
if b > a:
    print(f"b é maior que {a}")
elif b < a:
    print(f"b é menor que {a}")
else:
    print(f"b e {a} são iguais")

# exercício
# Checar se um número é par
numero = int(input("insira um número: "))
if numero%2 == 0:
    print(f"{numero} é par")
else:
    print(f"{numero} é impar")

# Verificar se o aluno é aprovado por média
nota = float(input("digite sua méda: "))
if nota >= 7:
    print("aprovado")
elif nota >=3:
    print("final")
else:
    print("reprovado")

# operadores and / or
a = int(input("Insira um número: "))
minimo = 0
b = 200
c = 300
maximo = 400
if a > b and a < c:
    print(f"{a} está entre b e c")
elif a < minimo or a > maximo:
    print(f"{a} é um número não permitido")
elif a < b:
    print(f"{a} é menor que b")
else: print(f"{a} é maior que c")

# Laços de repetição
## Jogo de adivinha
segredo = "girafa"
chute = ""
while chute != segredo:
    chute = input("tente adivinhar a palavra: ")
print("Acertou!")

for letra in "zootecnia":
    print(letra)
for i in range (10):
    print(i)
for i in range (2, 10):
    print(i)
for i in range (1, 10, 3):
    print(i)

# Exercício 3 chutes para adivinhar a palavra
segredo = "girafa"
chute = ""
limite = 5
contador = 1
sem_chance = False
while chute != segredo and not sem_chance:
    if contador <= limite:
        chute=input("chute qual pode ser a palavra: ")
        contador+=1
    else:
        sem_chance = True
if sem_chance:
    print("acabaram suas chances")
else:
    print("Acertou!")