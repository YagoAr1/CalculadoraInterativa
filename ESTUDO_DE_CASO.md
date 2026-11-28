# Estudo de Caso (Gestão): Planejando e entregando a Calculadora Interativa

> Trilha escolhida: **GESTÃO**, planejar um projeto definindo objetivo, entregas, prioridades, cronograma e riscos.
> Os trechos marcados com **[PREENCHER]** dependem de informações que só você tem (feedback do colega, datas reais).

---

## 1. Contexto

**Problema (fictício, mas realista):** quem está começando em programação costuma ter conhecimento espalhado em exercícios soltos e nenhum projeto completo para mostrar. Sem um projeto organizado, é difícil provar o que se sabe para professores e recrutadores.

**Público:**
- Quem avalia o portfólio (professor, recrutador) e precisa entender o projeto rápido
- Eu mesmo, como estudante que precisa consolidar o básico de Python

**Objetivo do projeto:** entregar, em poucos dias, um programa em Python básico, funcional, testado e bem documentado, publicado em um repositório organizado no GitHub.

---

## 2. Entrega (planejamento do projeto)

### 2.1 Objetivo e escopo

| | |
|---|---|
| **Objetivo** | Calculadora de terminal em Python básico, com menu, validação e histórico |
| **Dentro do escopo** | 5 operações, menu em laço, tratamento de erros, histórico da sessão, testes simples, README |
| **Fora do escopo** | Interface gráfica, salvar histórico em arquivo, expressões como `2+3*4` |

### 2.2 Entregas

1. `calculadora.py` funcionando
2. `testes.py` com testes automáticos
3. `README.md` com objetivo, contribuição e evidências
4. Repositório organizado e projeto fixado no perfil
5. Este estudo de caso

### 2.3 Prioridades (MoSCoW)

| Prioridade | Item |
|---|---|
| **Deve ter** | Somar, subtrair, multiplicar e dividir; menu que se repete; tratamento de divisão por zero |
| **Deveria ter** | Validação de texto inválido; histórico; README completo; testes |
| **Poderia ter** | Potência; aceitar vírgula decimal |
| **Fica para depois** | Interface gráfica; salvar histórico em arquivo |

### 2.4 Cronograma

| Etapa | Duração | Resultado |
|---|---|---|
| 1. Planejar escopo e prioridades | Dia 1 | Escopo e lista de entregas |
| 2. Implementar o núcleo (operações + menu) | Dia 1 a 2 | Calculadora básica rodando |
| 3. Validações e histórico | Dia 2 | Programa que não quebra com entradas erradas |
| 4. Testes | Dia 3 | `testes.py` passando |
| 5. Documentação (README) | Dia 3 | Repositório apresentável |
| 6. Feedback de um colega e revisão | Dia 4 | Ajustes registrados |
| 7. Publicação e perfil | Dia 4 | Repositório público e projeto fixado |

### 2.5 Riscos

| Risco | Probabilidade | Impacto | Como reduzi |
|---|---|---|---|
| Ampliar demais o escopo | Alta | Médio | Lista "fica para depois" definida desde o início |
| Programa travar com entrada inesperada | Alta | Alto | `try/except` e laços de validação |
| Esquecer de documentar | Média | Alto | README e estudo de caso viraram entregas do plano |
| Pouco tempo | Média | Médio | Prioridades MoSCoW: o essencial primeiro |
| Erro de lógica passar despercebido | Média | Alto | Testes automáticos com casos de erro |

---

## 3. Processo

**Etapas realizadas e minha contribuição:**

1. **Planejamento:** defini escopo, prioridades, cronograma e riscos (seção 2).
2. **Implementação:** construí as operações como funções pequenas e o menu com `while` e `if/elif/else`.
3. **Robustez:** adicionei leitura segura de números e tratamento de divisão por zero.
4. **Testes:** escrevi `testes.py` com `assert` para operações, casos de erro e formatação.
5. **Documentação:** escrevi o README com evidências de execução.
6. **Apoio de IA:** usei o Claude para estruturar o código e os documentos; executei os testes, conferi os resultados e ajustei o que fosse necessário. **[PREENCHER: ajuste para refletir o que você realmente fez e siga a regra da disciplina sobre uso de IA.]**

**Evidências:** testes passando (`Todos os testes passaram.`) e execuções de exemplo no [README](README.md).

---

## 4. Justificativas

| Decisão | Por quê |
|---|---|
| Terminal em vez de interface gráfica | O foco era o básico de Python; a interface gráfica aumentaria o escopo e o risco de atraso |
| Funções pequenas, uma por operação | Cada operação fica fácil de entender e de testar |
| Dicionário `OPERACOES` para o menu | Evita vários `if` repetidos e facilita incluir novas operações |
| Retornar `None` em casos inválidos | Deixa o programa tratar o erro e avisar, em vez de travar |
| Testes com `assert` | Simples, sem instalar nada e suficientes para provar o comportamento |
| MoSCoW para prioridades | Garante que o essencial seja entregue mesmo com pouco tempo |

---

## 5. Feedback

> O slide pede o retorno de um colega e a melhoria feita a partir dele. Eu não tenho esse retorno, então esta seção é um modelo para você preencher com o feedback real.

**Colega que revisou:** **[PREENCHER: nome]**

**Perguntas sugeridas para o colega:**
1. Você conseguiu rodar o projeto só com o README? Onde travou?
2. O menu e as mensagens são claros?
3. Qual entrada fez o programa se comportar de forma estranha?
4. O que você mudaria na organização do repositório?

**Retorno recebido:** **[PREENCHER]**

**Melhoria realizada a partir do feedback:** **[PREENCHER: o que você alterou e onde, por exemplo "adicionei X ao README" ou "troquei a mensagem Y"]**

---

## 6. Aprendizados

**Dificuldades**
- Lembrar de todos os casos de erro (texto, vírgula decimal, divisão por zero, raiz de número negativo)
- Resistir à vontade de adicionar funcionalidades fora do escopo

**Limitações**
- Faz uma operação por vez, sem expressões completas
- O histórico some quando o programa fecha
- Os testes cobrem as funções, mas não o menu interativo

**Próximos passos**
- Separar as operações em `operacoes.py`
- Salvar o histórico em arquivo
- Criar uma versão com interface gráfica (Tkinter)
- Tornar a avaliação de feedback um hábito em todo projeto

**O que levo comigo:** planejar antes de programar, definir o que fica de fora e provar que funciona com testes economizam tempo e deixam o projeto mais fácil de apresentar.
