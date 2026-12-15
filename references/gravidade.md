# Gravidade

Escala do modelo no Figma, de 0 a 4. Use o número junto do rótulo, sem traduzir para outra escala.

| Nível | Rótulo no modelo | Quando usar |
|-------|------------------|-------------|
| 0 | Apenas uma anotação | Observação sem impacto de usabilidade: dúvida, oportunidade ou nota para a equipe. |
| 1 | Ajuste de menor importância | O usuário percebe, mas conclui a tarefa sem esforço extra relevante. |
| 2 | Problema de prioridade baixa | Gera atrito ou retrabalho pontual, e a tarefa ainda é concluída. |
| 3 | Problema de prioridade alta | Causa erro, confusão ou abandono em parte dos usuários, e a tarefa fica custosa. |
| 4 | Crítico, imprescindível corrigir | Impede a conclusão da tarefa, causa perda de dado, ou barra o acesso de pessoas com deficiência. |

## Regras de classificação

1. Violação confirmada de critério WCAG A ou AA que bloqueia o uso por tecnologia assistiva é no mínimo 3.
2. Falha de contraste em texto de conteúdo principal é no mínimo 2.
3. Problema que ocorre em todas as telas do fluxo sobe um nível em relação ao mesmo problema isolado.
4. Na dúvida entre dois níveis, use o menor e registre a dúvida no card.
5. A gravidade da seção, no marcador do canto superior direito, é a maior gravidade entre os achados daquela tela.
6. Gravidade mede impacto na usabilidade, não esforço de correção. Esforço e prioridade de backlog são decisão da equipe com o Product Owner.

## Limites

Gravidade não é soma. Um elemento que viola duas heurísticas gera dois achados com gravidades independentes, e não um achado de gravidade dobrada.