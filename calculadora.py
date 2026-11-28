"""
Calculadora Interativa
----------------------
Projeto em Python básico: funções, dicionário, laço while,
if/elif/else, listas, f-strings e try/except.

Como executar:
    python calculadora.py
"""

import math

# Lista que guarda as contas feitas durante a execução
historico = []


# ---------- Operações ----------

def somar(a, b):
    return a + b


def subtrair(a, b):
    return a - b


def multiplicar(a, b):
    return a * b


def dividir(a, b):
    if b == 0:
        return None  # divisão por zero não é permitida
    return a / b


def potencia(a, b):
    try:
        resultado = a ** b
    except (ZeroDivisionError, OverflowError):
        return None
    if isinstance(resultado, complex):
        return None  # ex.: raiz de número negativo
    return resultado


# Cada opção do menu aponta para (símbolo, função, nome)
OPERACOES = {
    "1": ("+", somar, "Somar"),
    "2": ("-", subtrair, "Subtrair"),
    "3": ("*", multiplicar, "Multiplicar"),
    "4": ("/", dividir, "Dividir"),
    "5": ("^", potencia, "Potência"),
}


# ---------- Funções de apoio ----------

def formatar(numero):
    """Mostra 4.0 como 4 e 0.333333333 como 0.333333."""
    if abs(numero) < 1e15 and numero.is_integer():
        return str(int(numero))
    return str(round(numero, 6))


def ler_numero(mensagem):
    """Pede um número até o usuário digitar algo válido."""
    while True:
        texto = input(mensagem).strip().replace(",", ".")
        try:
            numero = float(texto)
        except ValueError:
            print("Valor inválido. Digite apenas números (ex.: 12 ou 3,5).")
            continue
        if not math.isfinite(numero):
            print("Valor inválido. Digite um número comum.")
            continue
        return numero


def mostrar_menu():
    print("\n=== CALCULADORA INTERATIVA ===")
    for codigo, (simbolo, _, nome) in OPERACOES.items():
        print(f"{codigo} - {nome} ({simbolo})")
    print("6 - Ver histórico")
    print("0 - Sair")


def mostrar_historico():
    if not historico:
        print("Nenhuma conta feita ainda.")
        return
    print("\n--- Histórico ---")
    for posicao, conta in enumerate(historico, start=1):
        print(f"{posicao}. {conta}")


def calcular(codigo):
    simbolo, funcao, _ = OPERACOES[codigo]
    a = ler_numero("Primeiro número: ")
    b = ler_numero("Segundo número: ")
    resultado = funcao(a, b)

    if resultado is None:
        print("Operação inválida (divisão por zero ou resultado indefinido).")
        return

    conta = f"{formatar(a)} {simbolo} {formatar(b)} = {formatar(resultado)}"
    historico.append(conta)
    print("Resultado:", conta)


# ---------- Programa principal ----------

def main():
    while True:
        mostrar_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao in OPERACOES:
            calcular(opcao)
        elif opcao == "6":
            mostrar_historico()
        elif opcao == "0":
            print("Até logo!")
            break
        else:
            print("Opção inválida. Tente de novo.")


if __name__ == "__main__":
    main()
