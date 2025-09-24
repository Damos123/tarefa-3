"""Soma das hipotenusas

Implementações das funções pedidas no exercício:
- e_hipotenusa(h): retorna True se h é comprimento de hipotenusa de um triângulo
  retângulo com catetos inteiros positivos.
- soma_hipotenusas(n): soma todos os inteiros entre 1 e n que são hipotenusa.

Inclui um pequeno teste quando executado como script.
"""
from __future__ import annotations
import math


def e_hipotenusa(h: int) -> bool:
    """Retorna True se existe inteiros positivos i, j tais que h^2 = i^2 + j^2.

    A função testa i de 1 até floor(h / sqrt(2)) (i <= j) e usa math.isqrt
    para verificar se a diferença é um quadrado perfeito.
    """
    if not isinstance(h, int) or h <= 0:
        return False
    # menor hipotenusa de um triângulo pitagórico é 5
    if h < 5:
        return False
    hh = h * h
    # i <= j, então i^2 <= hh/2 -> i <= h/sqrt(2)
    limite = int(h / math.sqrt(2))
    if limite < 1:
        limite = 1
    for i in range(1, limite + 1):
        j2 = hh - i * i
        if j2 <= 0:
            continue
        j = math.isqrt(j2)
        if j > 0 and j * j == j2:
            # encontrado catetos positivos i e j
            return True
    return False


# Permitimos o nome com acento como alias (útil para exercícios em PT-BR)
é_hipotenusa = e_hipotenusa


def soma_hipotenusas(n: int) -> int:
    """Soma todos os inteiros entre 1 e n que são hipotenusa de algum
    triângulo retângulo com catetos inteiros.

    A função itera h de 1 até n e usa e_hipotenusa para verificar.
    """
    if not isinstance(n, int) or n < 0:
        raise ValueError("n deve ser inteiro não-negativo")
    total = 0
    for h in range(1, n + 1):
        if e_hipotenusa(h):
            total += h
    return total


if __name__ == "__main__":
    # Testes simples / demonstração
    exemplo = 25
    esperado = 105
    resultado = soma_hipotenusas(exemplo)
    print(f"soma_hipotenusas({exemplo}) = {resultado} (esperado {esperado})")
    assert resultado == esperado, "Teste para n=25 falhou"
    # Casos adicionais
    assert soma_hipotenusas(0) == 0
    assert soma_hipotenusas(4) == 0
    # primeiros hipotenusas: 5,10,13,15,17,20,25 -> soma 105 (já verificado acima)
    print("Todos os testes rápidos passaram.")
