'''import math
print(math.pi)
'''
'''
import math as mt
print(mt.pi)
'''
'''
print(help("modules"))
print(help("math"))
'''
# Para propósitos de entendimento da sequência da aula, os imports estão no meio do código
# Mas o ideal é colocar todas os imports no início do arquivo

from math import sqrt
print(sqrt(144))

import time
tempo_inicial = time.time()
for i in range (5, 0, -1):
    print(i)
    time.sleep(1)
tempo_final = time.time()
execucao = tempo_final - tempo_inicial
print(execucao)

import random
lista = list(range(1, 61))
print(random.random()) # número aleatório de 0 a 1
print(random.randrange(1, 61)) # aleatório de 1 a 61
print(random.sample(lista, 5)) # 5 itens aleatório da lista