import random

# Cria uma lista com 100 números inteiros gerados aleatoriamente (0 a 100)
numeros = [random.randint(0, 100) for _ in range(100)]

# Separa números pares e ímpares
pares = [n for n in numeros if n % 2 == 0]
impares = [n for n in numeros if n % 2 != 0]

# Exibe as três listas
print("Lista original (100 números):")
print(numeros)
print(f"\nLista de pares ({len(pares)} números):")
print(pares)
print(f"\nLista de ímpares ({len(impares)} números):")
print(impares)
