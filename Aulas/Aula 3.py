# listas
nomes = ["joão", "maria", "josé"]
print(nomes)
print(nomes[0])
print(nomes[-1])

nomes.append("juliana")
print(nomes)

nomes.insert(1,"carlos")
print(nomes)

nomes.sort()
print(nomes)

nomes.pop()
print(nomes)

print(nomes.index("joão"))

# Lista de compras
lista = []
while True:
    adcionar = input("Quer adicionar algo na lista? S/N").upper()
    if adcionar == "S":
        lista.append(input("Qual item quer adicionar? "))
    elif adcionar == "N":
        break
    else:
        print("opção inválida")
print(lista)

# Tuplas são imutáveis, boas para armazenar constantes como coordenadas
# Sets não permitem alteração dos itens, mas pode adicionar e remover. 
## Não são ordenados e não permitem itens duplicados

# Dicionários
carro = {
    "marca" : "Ford",
    "modelo" : "Mustang",
    "ano" : 1964,
    "eletrico" : False,
    "cores" : ["Amarelo", "Azul", "Vermelho"]
}
a = carro.get("marca")
chaves = carro.keys()
valores = carro.values()
itens = carro.items()
print(f"{carro}\n")
print(f"{a}\n {chaves}\n {valores}\n {itens}")

for x, y in carro.items():
    print(x,y)
for x in carro:
    print(x)

# Criação de funções
'''def contagem_regressiva():
    print("5")
    print("4")
    print("3")
    print("2")
    print("1")
    print("pronto!")
contagem_regressiva()'''
# aprimorando 1
'''def contagem_regressiva():
    for i in range(5, 0, -1):
        print(i)
    print("pronto!")
contagem_regressiva()'''
# aprimorando 1
def contagem_regressiva(n):
    for i in range(n, 0, -1):
        print(i)
    print("pronto!")
contagem_regressiva(5)
## Variaveis definidas nas funções não existem fora dela, e não podem ser usadas fora da função
## Funções só retornam uma variável ou valor por vez. A variável pode ser uma coleção de valores.
def fibonacci(n):
    lista_fib = [0,1]
    for i in range(2, n):
        lista_fib.append(lista_fib[-1] + lista_fib[-2])
    return lista_fib
print(fibonacci(10))
## É recomendado colocar as funções no começo do código, para organização

# Manipulação de arquivos
arquivo = open("demonstração.txt", "r", encoding="utf-8")
print(arquivo.read())
arquivo.close()
arquivo = open("demonstração.txt", "a", encoding="utf-8")
arquivo.write("\nAgora estou escrevendo mais")
arquivo.close()
arquivo = open("demonstração.txt", "w", encoding="utf-8")
arquivo.write("\nOpa! Apaguei tudo")
arquivo.close()
## importante sempre fechar o arquivo depois de abrir e usar.

# Exercício
## Aprimorando a lista de compras
lista = []
while True:
    adcionar = input("Diga o que quer adicionar ou pressione Enter para sair")
    if adcionar:
        qnt = int(input("quantidade "))
        lista.append((adcionar, qnt))
    else:
        break
print(lista)

def salvar(item, qnt):
    f = open("lista de compras.txt", "a", encoding="utf-8")
    f.write(f"{qnt}, {item}\n")
    f.close()

while True:
    adcionar = input("Diga o que quer adicionar ou pressione Enter para sair")
    if adcionar:
        qnt = int(input("quantidade "))
        salvar(adcionar, qnt)
    else:
        break
print(lista)