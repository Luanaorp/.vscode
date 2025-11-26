from typing import Any, List, Optional
import sys


def enfileirar(fila: List[Any], elemento: Any) -> None:
    fila.append(elemento)


def desenfileirar(fila: List[Any]) -> Optional[Any]:
    if fila:
        return fila.pop(0)
    return None


def consultar(fila: List[Any]) -> Optional[Any]:
    return fila[0] if fila else None


def contar(fila: List[Any]) -> int:
    return len(fila)


def mostrar_fila(fila: List[Any]) -> None:
    print("Fila atual:", fila)


def menu() -> None:
    if not sys.stdin.isatty():
        print("Este script precisa de um terminal interativo. Abra o arquivo e use 'Run Python File in Terminal' ou execute pelo PowerShell.")
        return

    fila: List[Any] = []
    while True:
        print("\n--- Menu da Fila (Módulo 3) ---")
        print("1 - Enfileirar")
        print("2 - Desenfileirar")
        print("3 - Consultar (início)")
        print("4 - Contar elementos")
        print("5 - Mostrar fila completa")
        print("0 - Sair")
        try:
            escolha = input("Escolha uma opção: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nEntrada interrompida. Encerrando.")
            break

        if escolha == "1":
            valor = input("Valor a enfileirar: ").strip()
            try:
                valor_cast = int(valor)
            except ValueError:
                try:
                    valor_cast = float(valor)
                except ValueError:
                    valor_cast = valor
            enfileirar(fila, valor_cast)
            print(f"Enfileirado: {valor_cast}")
        elif escolha == "2":
            removido = desenfileirar(fila)
            if removido is None:
                print("Fila vazia. Nada a desenfileirar.")
            else:
                print(f"Desenfileirado: {removido}")
        elif escolha == "3":
            inicio = consultar(fila)
            if inicio is None:
                print("Fila vazia.")
            else:
                print(f"Início da fila: {inicio}")
        elif escolha == "4":
            print(f"Quantidade de elementos: {contar(fila)}")
        elif escolha == "5":
            mostrar_fila(fila)
        elif escolha == "0":
            print("Encerrando.")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    menu()
