import time
print("hello World!")
print("  /\\")
print(" /  \\")
print("/    \\")
print("------")

# Tipos de dados
a = "joão"  # str
b = 10      # int
c = 7.5     # float
d = True    # boolean

## área do retangulo

nome = input("nome: ")
print(f"{nome}")


largura = float(input("largura: "))
comprimento = float(input("comprimento: "))

area = largura * comprimento
print(f"a area é {area} m²")


a = int(input("digite um numero "))
b = 200
if a > b:
    print("a é maior que b")
elif a < b:
    print("a é menor que b")
else:
    print("a é igual a b")


a = int(input("insira um numero"))
b = 200
c = 300
if a < b:
    print("a é menor que b")
elif a > b:
    print("a é maior que b")
else:
    print("a é igual a b")



a = int(input("insira um numero"))
b = 200
c = 300
if a > b and a < c:
    print("a está entre b e c")
elif a > b or a > c:
    print("a não é o menor número")
else:
    print("a é igual a b")

i = 0
while i<=10:
    print(i)
    time.sleep(1)
    i+=1
print("fora do loop")

## Jogo de adivinhar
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

## For

for i in range(1,10):
    print(i)

##time.sleep(1)


for hora in range (24):
    if hora == 12:
        continue
    if hora == 23:
        break
    for minuto in range(60):
        for segundo in range(60):
            print(f"São {hora}h {minuto}min e {segundo}S")
