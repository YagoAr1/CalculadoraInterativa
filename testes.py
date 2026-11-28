"""
Testes simples da calculadora (apenas com assert, sem bibliotecas extras).

Como executar:
    python testes.py
"""

from calculadora import (
    somar, subtrair, multiplicar, dividir, potencia, formatar
)


def testar_operacoes():
    assert somar(2, 3) == 5
    assert subtrair(10, 4) == 6
    assert multiplicar(6, 7) == 42
    assert dividir(9, 3) == 3
    assert potencia(2, 10) == 1024


def testar_casos_de_erro():
    assert dividir(5, 0) is None          # divisão por zero
    assert potencia(0, -1) is None        # 0 elevado a expoente negativo
    assert potencia(-8, 0.5) is None      # raiz de número negativo


def testar_formatacao():
    assert formatar(4.0) == "4"
    assert formatar(2.5) == "2.5"
    assert formatar(1 / 3) == "0.333333"


if __name__ == "__main__":
    testar_operacoes()
    testar_casos_de_erro()
    testar_formatacao()
    print("Todos os testes passaram.")
