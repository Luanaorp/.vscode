import random
from typing import List, Tuple


def gerar_numeros(qtd: int = 100, minimo: int = 0, maximo: int = 100) -> List[int]:
    """Gera uma lista com `qtd` números inteiros aleatórios no intervalo [minimo, maximo]."""
    return [random.randint(minimo, maximo) for _ in range(qtd)]


def separar_pares_impares(numeros: List[int]) -> Tuple[List[int], List[int]]:
    """Retorna duas listas: (pares, impares) a partir da lista `numeros`."""
    pares = [n for n in numeros if n % 2 == 0]
    impares = [n for n in numeros if n % 2 != 0]
    return pares, impares


if __name__ == "__main__":
    numeros = gerar_numeros()
    pares, impares = separar_pares_impares(numeros)

    print("Lista original (100 números):")
    print(numeros)
    print(f"\nLista de pares ({len(pares)} números):")
    print(pares)
    print(f"\nLista de ímpares ({len(impares)} números):")
    print(impares)
