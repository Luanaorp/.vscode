"""
Arquivo final que contém:
- funções para gerar números e separar pares/ímpares
- script principal que exibe as listas
- função de testes (baseada nos testes existentes)
- opção para salvar listas em arquivos

Salve este arquivo e execute: python trabalho_python_da_faculdade.py --help
"""

import random
from typing import List, Tuple
import argparse
import json
import os


def gerar_numeros(qtd: int = 100, minimo: int = 0, maximo: int = 100) -> List[int]:
    """Gera uma lista com `qtd` números inteiros aleatórios no intervalo [minimo, maximo]."""
    return [random.randint(minimo, maximo) for _ in range(qtd)]


def separar_pares_impares(numeros: List[int]) -> Tuple[List[int], List[int]]:
    """Retorna duas listas: (pares, impares) a partir da lista `numeros`."""
    pares = [n for n in numeros if n % 2 == 0]
    impares = [n for n in numeros if n % 2 != 0]
    return pares, impares


def salvar_listas(pares: List[int], impares: List[int], diretorio: str) -> Tuple[str, str]:
    """Salva as listas em arquivos JSON dentro de `diretorio` e retorna os caminhos."""
    os.makedirs(diretorio, exist_ok=True)
    path_pares = os.path.join(diretorio, "pares.json")
    path_impares = os.path.join(diretorio, "impares.json")
    with open(path_pares, "w", encoding="utf-8") as f:
        json.dump(pares, f, ensure_ascii=False, indent=2)
    with open(path_impares, "w", encoding="utf-8") as f:
        json.dump(impares, f, ensure_ascii=False, indent=2)
    return path_pares, path_impares


def run_tests() -> None:
    """Executa testes simples equivalentes aos arquivos em tests/."""
    # Test gerar_numeros tamanho
    nums = gerar_numeros(10, 0, 10)
    assert len(nums) == 10, "gerar_numeros retornou tamanho diferente do esperado"

    # Test separar_pares_impares
    sample = [1, 2, 3, 4, 5, 6]
    pares, impares = separar_pares_impares(sample)
    assert pares == [2, 4, 6], f"pares incorretos: {pares}"
    assert impares == [1, 3, 5], f"ímpares incorretos: {impares}"

    print("Todos os testes passaram com sucesso.")


def main():
    parser = argparse.ArgumentParser(description="Gera números aleatórios e separa pares e ímpares")
    parser.add_argument("-q", "--qtd", type=int, default=100, help="Quantidade de números a gerar")
    parser.add_argument("--min", type=int, default=0, help="Valor mínimo gerado")
    parser.add_argument("--max", type=int, default=100, help="Valor máximo gerado")
    parser.add_argument("--salvar", type=str, default=None, help="Diretório para salvar as listas (JSON)")
    parser.add_argument("--tests", action="store_true", help="Executa testes embutidos")

    args = parser.parse_args()

    if args.tests:
        run_tests()
        return

    numeros = gerar_numeros(args.qtd, args.min, args.max)
    pares, impares = separar_pares_impares(numeros)

    print("Lista original ({} números):".format(len(numeros)))
    print(numeros)
    print(f"\nLista de pares ({len(pares)} números):")
    print(pares)
    print(f"\nLista de ímpares ({len(impares)} números):")
    print(impares)

    if args.salvar:
        p_pares, p_impares = salvar_listas(pares, impares, args.salvar)
        print(f"\nListas salvas em: {p_pares} e {p_impares}")


if __name__ == "__main__":
    main()
