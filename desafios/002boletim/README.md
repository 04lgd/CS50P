# Desafio 02: boletim da turma

Exercício extra proposto por IA (Claude) para praticar o conteúdo das aulas 0, 1 e 2 do CS50P: funções, condicionais, loops, listas e dicionários.

## O problema

Um programa que cadastra alunos e suas notas e, no final, mostra um resumo da turma:

- pede nome e nota (0 a 10) de cada aluno, em loop, até o usuário digitar `fim` no lugar do nome
- recusa nome vazio e pede de novo a nota quando ela está fora de 0 a 10
- guarda os alunos em uma lista de dicionários
- no final mostra a lista numerada com nota e conceito, a média da turma, o melhor aluno (no empate, o primeiro digitado) e quantos tiraram 6 ou mais
- se ninguém foi cadastrado, mostra `Nenhum aluno cadastrado.`

Conceitos: A (9 ou mais), B (8 ou mais), C (7 ou mais), D (6 ou mais) e F (abaixo de 6).

## Como foi resolvido

- **Cadastro com loop `while True`:** o laço termina com `break` quando o nome digitado é `fim`, em qualquer combinação de maiúsculas e com espaços extras. Nome e nota têm loops de validação próprios.
- **Dados em lista de dicionários:** cada aluno é um dicionário com `Nome`, `Nota` e `Conceito`, e a turma é uma lista deles, o mesmo formato visto na aula 2.
- **Funções separadas por responsabilidade:** `conceito`, `media` e `melhor` só calculam e devolvem valores, sem `input` nem `print`. `imprimir` cuida da exibição da lista, e `main` coordena o fluxo.
- **Casos de borda:** `media` e `melhor` devolvem `None` para uma lista vazia, e o `main` trata esse caso antes de mostrar os resultados.
- **Maior nota sem funções prontas:** a média e o melhor aluno são calculados com loops, sem `sum()` ou `max()`. No empate vence quem foi digitado primeiro, porque a comparação usa `>` e não `>=`.
- **Formatação:** notas e média saem com duas casas e vírgula decimal.
- **Testes com `assert`:** 15 casos cobrindo os limites de cada conceito (6, 7, 8, 9 e 10, e valores logo abaixo), a média, o melhor aluno, o empate e a lista vazia.

## Exemplo de execução

```
---- Iniciando cadastro de alunos! ----
Insira o nome do aluno: laura
Insira a nota do aluno: 9.5
Insira o nome do aluno: ana
Insira a nota do aluno: 5
Insira o nome do aluno: fim
--- Lista dos alunos ---
1. Laura: 9,50 (A)
2. Ana: 5,00 (F)
--- Fim da Lista ---
Media dos alunos: 7,25
Melhor aluno: Laura, 9,50 (A).
Quantidade de alunos com nota maior ou igual a 6 pontos: 1
```