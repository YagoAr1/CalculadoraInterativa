# 🧮 Calculadora Interativa

Calculadora de terminal feita em **Python básico**, com menu, validação de entradas e histórico das contas.

## 🎯 Objetivo

Praticar os fundamentos de Python (funções, condicionais, laços, listas, dicionários e tratamento de erros) construindo um programa pequeno, útil e fácil de testar, para compor o meu portfólio.

## ✨ O que a calculadora faz

- Soma, subtração, multiplicação, divisão e potência
- Menu interativo que se repete até o usuário escolher sair
- Aceita vírgula ou ponto nos decimais (`3,5` ou `3.5`)
- Pede o número de novo se o usuário digitar texto inválido
- Avisa em caso de divisão por zero ou resultado indefinido, sem travar
- Guarda e mostra o histórico das contas da sessão

## ▶️ Como executar

Requisito: Python 3.8 ou superior.

```bash
git clone https://github.com/YagoAr1/CalculadoraInterativa.git
cd CalculadoraInterativa
python calculadora.py
```

Para rodar os testes:

```bash
python testes.py
```

## 📁 Estrutura

```
CalculadoraInterativa/
├── calculadora.py        # programa principal
├── testes.py             # testes simples com assert
├── ESTUDO_DE_CASO.md     # estudo de caso para o portfólio
└── README.md
```

## 🧠 Conceitos de Python usados

| Conceito | Onde aparece |
|---|---|
| Funções | `somar`, `subtrair`, `multiplicar`, `dividir`, `potencia`, `calcular`, `main` |
| Condicionais (`if/elif/else`) | Escolha da opção no menu |
| Laço `while` | Menu principal e leitura de números |
| Listas | `historico` |
| Dicionários | `OPERACOES` (opção → símbolo, função, nome) |
| `try/except` | Conversão de texto para número e operações de risco |
| f-strings | Mensagens e formatação das contas |

## 🤝 Contribuição

- **Autor:** @YagoAr1
- **O que fiz:** defini o objetivo e o escopo, implementei a calculadora, executei os testes e documentei o projeto.
- **Uso de IA:** usei o Claude (Anthropic) como apoio para estruturar o código e a documentação; revisei, executei e entendi o resultado.

## 🔎 Evidências

**Testes automáticos**

```
$ python testes.py
Todos os testes passaram.
```

**Exemplo de execução**

```
Escolha uma opção: 1
Primeiro número: abc
Valor inválido. Digite apenas números (ex.: 12 ou 3,5).
Primeiro número: 4
Segundo número: 5
Resultado: 4 + 5 = 9
```

**Histórico de uma sessão**

```
--- Histórico ---
1. 2 + 3 = 5
2. 10 / 4 = 2.5
3. 2.5 ^ 2 = 6.25
4. 5 * 2 = 10
```

Divisão por zero também é tratada:

```
Operação inválida (divisão por zero ou resultado indefinido).
```

## 📝 Registro breve

**O que melhorei hoje:** transformei uma ideia simples de calculadora em um programa que não quebra com entradas erradas (texto, vírgula decimal, divisão por zero) e criei testes para provar isso.

**Próximo ajuste:** separar a lógica das operações em um arquivo próprio (`operacoes.py`) e adicionar mais testes de casos extremos.

## 🚀 Próximos passos

- Separar as operações em um módulo próprio
- Salvar o histórico em arquivo
- Criar uma versão com interface gráfica (Tkinter)
