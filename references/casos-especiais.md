# Casos especiais

| Situação | O que fazer |
|----------|-------------|
| Print de uma tela só, sem fluxo | Avalie o que é verificável e declare no relatório que as heurísticas dependentes de fluxo, 1, 3 e 7, foram avaliadas parcialmente. |
| O mesmo problema em várias telas | Registre uma vez, liste as telas afetadas e suba um nível de gravidade. Não repita o mesmo card em cada seção. |
| Um elemento viola duas heurísticas | Registre dois achados, um por heurística, cada um com sua gravidade. Não some gravidades. |
| Problema é de regra de negócio | Registre como gravidade 0 e marque explicitamente que a decisão é de produto, não de design. |
| Wireframe de baixa fidelidade | Não avalie contraste, tipografia ou tamanho de alvo. Limite-se a estrutura, fluxo e nomenclatura, e diga isso no relatório. |
| Mais achados do que cabem no frame | Pontos de revisão usa auto layout e cresce. Nunca corte achados por espaço. |
| Arquivo é FigJam ou Slides | `get_metadata` e `get_design_context` não funcionam. Use `get_screenshot` ou peça prints. |
| Texto ilegível no print | Registre que está ilegível e peça print em resolução maior. Não deduza o conteúdo. |

## Divergência entre avaliadores

O modelo prevê sessão de consenso para dois casos. Em ambos, apresente as duas leituras e a razão de cada uma, sem escolher sozinho, e mantenha a divergência registrada no card até haver consenso.

| Divergência | Encaminhamento |
|-------------|----------------|
| Avaliadores aplicaram heurísticas diferentes à mesma tela | Organize discussão sobre as interpretações, com exemplos e casos de uso, até chegar a consenso sobre qual heurística descreve a situação. |
| Avaliadores deram gravidades diferentes ao mesmo problema | Discuta cada divergência para entender as perspectivas sobre o impacto, e nivele a classificação. |

## Dúvidas comuns respondidas pelo modelo

| Pergunta | Resposta registrada no documento |
|----------|----------------------------------|
| Quem faz os ajustes? | Depende do problema: negócios, técnicos, redatores ou designers, e mais de uma pessoa pode estar envolvida. |
| A prioridade segue a gravidade? | Gravidade é critério importante, mas a ordem considera esforço e impacto, e é decidida pela equipe com o Product Owner. |
| Devo propor soluções? | Sugestão é bem vinda e não obrigatória. A decisão fica com design e desenvolvimento após revisar os problemas. |
| O trabalho do avaliador terminou? | A fase principal fecha na entrega do relatório. Uma avaliação de acompanhamento pode verificar o que foi resolvido. |