from separa_pares_impares.separa import gerar_numeros, separar_pares_impares


def test_gerar_numeros_tamanho():
    nums = gerar_numeros(10, 0, 10)
    assert len(nums) == 10


def test_separar_pares_impares():
    nums = [1, 2, 3, 4, 5, 6]
    pares, impares = separar_pares_impares(nums)
    assert pares == [2, 4, 6]
    assert impares == [1, 3, 5]
