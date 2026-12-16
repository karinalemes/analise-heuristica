# Skill de análise heurística

Skill para Claude que conduz análise heurística de interfaces com as 10 heurísticas de Nielsen e os critérios WCAG 2.2 nível AA, classifica cada achado na escala de gravidade de 0 a 4 e entrega o resultado no formato do modelo de Avaliação Heurística no Figma.

## Antes de começar, o que você precisa ter

A skill foi feita para trabalhar com um modelo de relatório no Figma. Ela não cria esse modelo, ela preenche o seu.

O modelo precisa ter uma seção que se repita a cada tela avaliada, com quatro elementos: um campo para o nome da tela, um espaço para o print da interface, uma lista de cards onde entra um achado por vez, e um marcador de gravidade com cinco variações, de 0 a 4. É o formato descrito em `references/modelo-figma.md`, que você pode reproduzir no seu próprio arquivo.

Para que a skill escreva no arquivo, também é preciso que o conector do Figma esteja ativo e que você tenha o link do arquivo.

### E se você não tiver o modelo

A skill continua útil. Os cinco primeiros passos, que são a análise em si, rodam normalmente e terminam na tabela de achados, com tela, heurística violada, gravidade, evidência e impacto de cada problema. O que fica de fora é só a montagem automática no Figma, no passo 6.

Em outras palavras: sem o modelo, você recebe a análise pronta e monta o documento à mão, no formato que preferir.

## O que ela faz

Dado um conjunto de prints de tela ou um arquivo Figma, a skill percorre um fluxo de sete passos: confirma o escopo, reúne as entradas, aplica as heurísticas uma a uma, passa os critérios de acessibilidade, monta a tabela de achados para revisão, escreve as seções no arquivo do Figma e fecha com o relatório consolidado.

O ponto de controle fica no passo 5. A tabela de achados é apresentada para aceite antes de qualquer escrita no Figma, porque corrigir texto custa menos que refazer seção no arquivo.

## Estrutura

```
analise-heuristica/
├── SKILL.md                      fluxo, regras, pedidos diretos e erros comuns
├── references/
│   ├── heuristicas-nielsen.md    o que procurar em cada uma das 10 heurísticas
│   ├── wcag-2-2-aa.md            18 critérios verificáveis em tela, com níveis
│   ├── gravidade.md              escala de 0 a 4 e regras de classificação
│   ├── modelo-figma.md           anatomia do modelo e ordem de preenchimento
│   ├── formatos.md               formatos de saída e três exemplos
│   └── casos-especiais.md        situações fora do fluxo e divergências
└── scripts/
    └── contraste.py              medidor de contraste segundo a WCAG 2.2
```

O `SKILL.md` funciona como roteador. Cada referência é carregada apenas no passo que a usa, em vez de tudo entrar em contexto de uma vez.

## Escala de gravidade

A escala segue o modelo no Figma, e não a nomenclatura de crítico, alto, médio e baixo.

| Nível | Rótulo |
|-------|--------|
| 0 | Apenas uma anotação |
| 1 | Ajuste de menor importância |
| 2 | Problema de prioridade baixa |
| 3 | Problema de prioridade alta |
| 4 | Crítico, imprescindível corrigir |

Três regras governam a classificação: violação que bloqueia tecnologia assistiva é no mínimo 3, falha de contraste em texto de conteúdo principal é no mínimo 2, e problema presente em todo o fluxo sobe um nível em relação ao mesmo problema isolado.

## Script de contraste

```bash
python3 scripts/contraste.py <cor_frente> <cor_fundo> [tamanho_px] [--negrito]
```

Exemplo:

```bash
$ python3 scripts/contraste.py 9A9A9A FFFFFF 14
Razao de contraste: 2.81:1
Classificacao: texto normal (14px)

1.4.3 Contraste minimo (AA), texto normal: minimo 4.5:1 -> FALHA
1.4.11 Contraste nao textual (AA): minimo 3:1 -> PASSA
```

O script implementa a fórmula de luminância relativa da especificação e considera texto grande a partir de 24px, ou 18.66px em negrito. Ele existe porque a skill proíbe afirmar que o contraste reprovou sem medir: sem valores de cor, o item é registrado como pendente de verificação, nunca como violação.

Requer apenas Python 3, sem dependências externas.

## Limites assumidos

A skill recusa avaliar o que a entrada não permite verificar. Em print estático, foco de teclado, ordem de tabulação, refluxo e nome e função de controles customizados são declarados como pendentes, com a indicação de qual entrada resolveria, em vez de virarem achado.

Ela também não decide por você. Sugestão de solução é opcional e sempre marcada como sugestão, a ordem de correção é tratada como decisão da equipe com o Product Owner, e divergências entre avaliadores são apresentadas com as duas leituras em vez de resolvidas de um lado só.

Todo relatório fecha com a ressalva de que avaliação heurística complementa, mas não substitui, teste de usabilidade.

## Referências do método

- 10 Heurísticas de Usabilidade para Design de Interface do Usuário, Nielsen Norman Group
- Heuristic Evaluation: How to Conduct a Heuristic Evaluation, Interaction Design Foundation
- Web Content Accessibility Guidelines 2.2, W3C
