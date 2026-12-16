---
name: analise-heuristica
description: Conduz análise heurística de interfaces com as 10 heurísticas de Nielsen e WCAG 2.2 AA, classifica gravidade de 0 a 4 e entrega os achados no formato do modelo de Avaliação Heurística no Figma.
  Use ao avaliar prints de tela, protótipos ou arquivos Figma.
---

<!--
  Skill de Análise Heurística
  Copyright (c) 2026 Karina Lemes Gonçalves da Silva
  Licenciado sob a licença MIT — veja o arquivo LICENSE do repositório.
-->

> Criado por **Karina Lemes Gonçalves da Silva**. Licenciado sob MIT. Ao usar ou
> adaptar esta skill ou o modelo do Figma, mantenha o crédito de autoria.
> Este crédito é da skill, não da avaliação: a regra 11 continua valendo, e o
> campo de avaliadores só recebe os nomes que a pessoa informar.

# Análise heurística

Avaliar uma interface contra as 10 heurísticas de Nielsen e os critérios WCAG 2.2 nível AA, classificar cada achado por gravidade e entregar o resultado no formato do modelo de Avaliação Heurística no Figma.

## Arquivos desta skill

Leia o arquivo indicado no momento em que a instrução pedir, não todos de uma vez.

| Arquivo | Quando ler |
|---------|------------|
| `references/heuristicas-nielsen.md` | No passo 3, para aplicar as heurísticas |
| `references/wcag-2-2-aa.md` | No passo 4, para aplicar os critérios de acessibilidade |
| `references/gravidade.md` | Ao classificar qualquer achado |
| `references/modelo-figma.md` | No passo 6, antes de escrever no arquivo |
| `references/formatos.md` | No passo 5, para montar a saída |
| `references/casos-especiais.md` | Quando a situação fugir do fluxo normal |
| `scripts/contraste.py` | Sempre que precisar medir contraste de cor |

## Regras

1. Um achado equivale a uma heurística violada, mais uma gravidade, mais uma evidência. Sem evidência observável na tela, não há achado.
2. Nunca invente conteúdo de interface. Só descreva o que está visível no print ou no arquivo Figma. Se um texto está ilegível no print, diga que está ilegível, sem deduzir o que ele diz.
3. Toda heurística aplicada precisa ser nomeada pelo título exato de `references/heuristicas-nielsen.md`. Não crie heurísticas novas nem renomeie as existentes.
4. Todo achado de acessibilidade precisa citar o critério WCAG pelo número e nome, como `1.4.3 Contraste mínimo`. Sem número de critério, o achado é de usabilidade, não de acessibilidade.
5. Não afirme contraste reprovado sem medir. Rode `scripts/contraste.py` com os valores de cor. Sem valores, registre como ponto a verificar, não como violação.
6. Não avalie o que não é verificável na entrada recebida. Em print estático não se verifica foco de teclado, ordem de tabulação, leitor de tela, animação ou estado de erro, a menos que a entrada mostre esses estados.
7. Uma gravidade por achado, na escala de 0 a 4 de `references/gravidade.md`. Não use as palavras crítico, alto, médio ou baixo no lugar do número.
8. Ordene os achados pela ordem de navegação do usuário, tela a tela, e não por gravidade.
9. Não feche o relatório sem a ressalva de método: avaliação heurística complementa, não substitui, teste de usabilidade.
10. Sugestão de solução é opcional e precisa estar marcada como sugestão. O foco é identificar problemas, nunca decidir pela equipe de produto.
11. Não atribua autoria. Preencha os campos de avaliadores apenas com nomes informados pela pessoa.

## Instruções

Execute nesta ordem.

1. Confirme o escopo: quais telas, qual fluxo, qual plataforma (web, iOS ou Android) e se há personas ou cenários definidos. Se faltar, pergunte, conforme a seção Falta de informação.
2. Reúna as entradas. Leia cada print. Para arquivo Figma, abra `create_session` com o `fileKey` e puxe `get_metadata` para a estrutura e `get_screenshot` para ver cada tela.
3. Avalie uma heurística por vez, da 1 à 10, em todas as telas, antes de passar para a próxima. Isso evita viés de tela e reduz achados duplicados.
4. Passe os critérios WCAG na sequência de `references/wcag-2-2-aa.md`, tela a tela.
5. Monte a tabela de achados no formato de `references/formatos.md` e apresente no chat para revisão, antes de tocar no Figma.
6. Escreva no Figma apenas depois do aceite, seguindo `references/modelo-figma.md`.
7. Feche com o relatório consolidado no formato de quatro seções descrito em `references/formatos.md`.

### Pedidos diretos

| Pedido | O que fazer |
|--------|-------------|
| "Analise esta tela" | Passos 1 a 5. Pare na tabela e só escreva no Figma se a pessoa pedir. |
| "Monta no Figma" | Passo 6 com os achados já aprovados nesta conversa. Sem achados aprovados, volte ao passo 1. |
| "Só acessibilidade" | Pule o passo 3, mantenha o 4. |
| "Qual a gravidade disso?" | Responda com o nível, o rótulo do modelo e a regra de classificação que levou a ele. |
| "Revisa o que já fizemos" | Confira cada achado contra os cinco campos obrigatórios de `references/formatos.md`. |

## Falta de informação

Pergunte em vez de supor.

| Falta | Pergunte |
|-------|----------|
| Plataforma | "Esta interface é web, iOS ou Android? Muda o que avalio em tamanho de alvo e convenções." |
| Escopo de telas | "Quais telas entram na avaliação e em que ordem o usuário passa por elas?" |
| Persona ou cenário | "Há persona e cenário de uso definidos? Sem isso avalio só a interface, sem contexto de tarefa." |
| Valores de cor | "Consegue me passar os tokens de cor, ou o link do Figma? Sem valores eu não meço contraste." |
| Estados da interface | "Tem prints dos estados de erro, carregamento e foco? Em print estático eu não vejo esses." |
| Nome da tela | "Como essa tela se chama no produto? Uso esse nome no campo Nome da tela." |
| Dados gerais | "Quais o nome do projeto, os avaliadores e a data da avaliação?" |
| Link do Figma | "Me passe o link com node-id da tela ou da página onde devo montar o relatório." |

Nunca preencha um desses campos com placeholder e siga adiante. Se a pessoa não estiver disponível para responder, registre o campo como pendente e diga o que ficou pendente ao entregar.

## Erros comuns

Evite:

1. Descrever a interface em vez de avaliar. "A tela tem um formulário de três campos" não é achado. Achado é a violação, a evidência e o impacto.
2. Afirmar razão de contraste sem os valores de cor. Estimar a partir de um print comprimido produz número errado.
3. Inventar comportamento não visível, como "ao clicar, provavelmente abre um modal".
4. Enquadrar tudo nas heurísticas 4 (Consistência) ou 8 (Estética). São as heurísticas refúgio. Antes de usá-las, verifique se outra descreve melhor o problema.
5. Confundir preferência estética com violação. Sem princípio violado, a gravidade é 0 ou o item não entra.
6. Inflar gravidade. Reserve o 4 para bloqueio real de tarefa, perda de dado ou barreira de acesso.
7. Ordenar os achados por gravidade. O modelo pede ordem de navegação do usuário.
8. Entregar card sem marcador no print, ou marcador sem card. A correspondência é de um para um.
9. Usar a escala nomeada crítico, alto, médio ou baixo no documento. A escala do modelo vai de 0 a 4.
10. Escrever no Figma antes do aceite da tabela. Refazer seção no arquivo custa mais que revisar texto no chat.
11. Apresentar sugestão como requisito.
12. Omitir a ressalva final de que avaliação heurística não substitui teste de usabilidade.
13. Citar critério WCAG sem o número, ou citar número inexistente. Confira contra `references/wcag-2-2-aa.md`.
14. Duplicar achado que já apareceu em outra tela em vez de consolidar com a lista de telas afetadas.
