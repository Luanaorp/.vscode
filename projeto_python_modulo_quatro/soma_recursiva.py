# Função recursiva para somar números de 1 até n
def soma_recursiva(n):
    if n == 1:
        return 1
    else:
        return n + soma_recursiva(n - 1)

# Programa principal
print("Programa para somar números de 1 até N")
print()

numero = int(input("Digite um número positivo: "))

if numero > 0:
    resultado = soma_recursiva(numero)
    print(f"A soma de 1 até {numero} é: {resultado}")
else:
    print("Por favor, digite um número positivo!")
