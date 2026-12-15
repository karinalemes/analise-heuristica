# Formatos de saída

## Campos obrigatórios do achado

Um achado só está pronto com os cinco campos preenchidos: tela, heurística ou critério WCAG, gravidade, evidência observada e impacto no usuário. Faltando qualquer um, não registre e pergunte.

## Tabela de achados

Entregue no chat antes de escrever no Figma.

| # | Tela | Heurística ou WCAG | Gravidade | Evidência | Impacto | Sugestão |
|---|------|--------------------|-----------|-----------|---------|----------|

Para exportar para planilha, use este cabeçalho:

```csv
#,Tela,Heuristica ou WCAG,Gravidade,Evidencia,Impacto,Sugestao
```

## Card de ponto de revisão

```
[Variante do Card: nome da heurística]
[gravidade de 0 a 4] o que foi observado na tela.
Impacto: consequência para o usuário.
Sugestão: opcional, sempre marcada como sugestão
```

## Relatório final consolidado

Quatro seções, nesta ordem, que é a do modelo:

1. Dados gerais: nome do projeto, avaliadores, data ou período.
2. Método utilizado: técnica aplicada e lista das heurísticas e critérios usados.
3. Problemas: por tela, na ordem de navegação, com print, tela afetada, heurística violada e gravidade.
4. Conclusão: finalidade do relatório e a ressalva de que avaliação heurística não substitui teste de usabilidade.

## Exemplo 1, achado de usabilidade

Entrada: print da tela de checkout com um botão Finalizar e, ao lado, um link Cancelar pedido sem confirmação.

Saída:

| # | Tela | Heurística ou WCAG | Gravidade | Evidência | Impacto | Sugestão |
|---|------|--------------------|-----------|-----------|---------|----------|
| 1 | Checkout | 5 Prevenção de erros | 3 | O link Cancelar pedido fica adjacente ao botão Finalizar e não há etapa de confirmação visível. | Toque acidental descarta o pedido montado, sem caminho de recuperação na tela. | Exigir confirmação antes de descartar, ou afastar o link da ação primária. |

Card correspondente:

```
[Card: Prevenção de erros]
[3] O link Cancelar pedido fica adjacente ao botão Finalizar e não há etapa de confirmação visível.
Impacto: toque acidental descarta o pedido montado, sem caminho de recuperação na tela.
Sugestão: exigir confirmação antes de descartar, ou afastar o link da ação primária.
```

## Exemplo 2, achado de acessibilidade com valores de cor

Entrada: arquivo Figma, texto de apoio #9A9A9A sobre fundo #FFFFFF, tamanho 14px.

Medição: `python3 scripts/contraste.py 9A9A9A FFFFFF 14`

Saída:

| # | Tela | Heurística ou WCAG | Gravidade | Evidência | Impacto | Sugestão |
|---|------|--------------------|-----------|-----------|---------|----------|
| 2 | Cadastro | 1.4.3 Contraste mínimo, AA | 2 | Texto de apoio #9A9A9A sobre #FFFFFF a 14px, com razão medida abaixo do mínimo de 4.5:1. | Instrução de preenchimento fica ilegível para pessoas com baixa visão. | Escurecer o texto até atingir pelo menos 4.5:1. |

## Exemplo 3, o que não registrar

Entrada: print estático da tela de login.

Saída errada: "2.4.7 Foco visível, não há indicador de foco."

Saída correta: "Foco de teclado, critério 2.4.7, não é verificável em print estático. Para avaliar, preciso do protótipo navegável ou de prints dos estados de foco."