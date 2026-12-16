# Desafio 01: preço do ingresso

Exercício extra proposto por IA (Claude) para praticar o conteúdo das aulas 0 e 1 do CS50P: funções, entrada de dados, strings e condicionais.

## O problema

Calcular o preço de um ingresso a partir da idade e do dia da semana:

- menos de 6 anos: grátis
- de 6 a 12 anos ou 60 anos ou mais: R$ 20
- demais idades: R$ 40
- às quartas, 20% de desconto sobre o valor já calculado
- idade negativa é inválida

## Como foi resolvido

- **Lógica separada da interface:** `preco(idade, dia)` só calcula e devolve o valor, sem `input` nem `print`. `main()` cuida da conversa com o usuário. Assim a função pode ser testada sozinha.
- **Normalização dentro da função:** o dia é limpo com `strip()` e `capitalize()` dentro de `preco`. Na primeira versão a limpeza estava em `main`, e os testes falhavam porque chamavam `preco` direto. Uma função não deve depender de quem a chama ter tratado os dados.
- **Entrada inválida:** `preco` devolve `None` para idade negativa, e `main` decide o que mostrar.
- **Testes com `assert`:** 11 casos cobrindo os limites das faixas (5, 6, 12, 13, 59 e 60 anos), o desconto de quarta, dia com espaços e maiúsculas, e idade inválida.
- **Formatação:** o valor sai com duas casas e vírgula decimal (`R$ 32,00`).

## O que ficou de fora (por enquanto)

- Saudação só com o primeiro nome em formato de nome próprio. Depende de `split()` e indexação, que ainda não vi.
- Pedir a idade de novo quando for inválida. Depende de loops, que é o conteúdo da próxima aula.

## Possíveis melhorias

- Calcular o valor base primeiro e aplicar o desconto de quarta uma única vez, em vez de repetir o `if` em dois ramos.
- Tratar entradas que não são número, o que virá com exceções.