# WCAG 2.2, níveis A e AA verificáveis em tela

Percorra na ordem, tela a tela. O nível está na coluna final.

| Critério | Verificar | Nível |
|----------|-----------|-------|
| 1.1.1 Conteúdo não textual | Ícones, imagens e botões só com ícone têm alternativa textual | A |
| 1.3.1 Informações e relações | Hierarquia, rótulos de campo e agrupamentos são estruturais, não só visuais | A |
| 1.4.1 Uso de cor | Cor não é o único meio de transmitir informação, estado ou erro | A |
| 1.4.3 Contraste mínimo | Texto normal com no mínimo 4.5:1; texto grande, a partir de 24px ou 18.66px em negrito, com no mínimo 3:1 | AA |
| 1.4.4 Redimensionar texto | Layout suporta texto a 200% sem perda de conteúdo ou função | AA |
| 1.4.10 Refluxo | Conteúdo em coluna única a 320px de largura, sem rolagem em dois eixos | AA |
| 1.4.11 Contraste não textual | Bordas de campo, ícones informativos e indicadores de estado com no mínimo 3:1 | AA |
| 2.4.4 Finalidade do link | O destino do link é compreensível pelo próprio texto | A |
| 2.4.6 Cabeçalhos e rótulos | Títulos e rótulos descrevem tópico ou finalidade | AA |
| 2.4.7 Foco visível | Existe indicador de foco de teclado | AA |
| 2.4.11 Foco não obscurecido | Elemento focado não fica coberto por barra fixa, modal ou toast | AA |
| 2.5.8 Tamanho do alvo mínimo | Alvos de toque com no mínimo 24 por 24px, ou espaçamento equivalente | AA |
| 3.2.4 Identificação consistente | Componentes com a mesma função têm o mesmo rótulo e ícone | AA |
| 3.3.1 Identificação de erro | O erro é descrito em texto, não apenas sinalizado | A |
| 3.3.2 Rótulos ou instruções | Campos têm rótulo persistente, não só placeholder | A |
| 3.3.7 Entrada redundante | O usuário não reinforma dados já fornecidos no mesmo fluxo | A |
| 3.3.8 Autenticação acessível | Login não exige teste cognitivo sem alternativa | AA |
| 4.1.2 Nome, função, valor | Controles customizados expõem nome, função e estado | A |

## O que não é verificável em print estático

Não registre violação destes a partir de imagem parada, a menos que a entrada mostre o estado:

- 2.4.7 Foco visível e 2.4.11 Foco não obscurecido, que dependem de navegação por teclado.
- 3.3.1 Identificação de erro, se nenhum print mostra a tela em erro.
- 4.1.2 Nome, função, valor, que depende de inspeção de código ou leitor de tela.
- 1.4.4 Redimensionar texto e 1.4.10 Refluxo, que dependem de teste em tamanhos diferentes.

Nestes casos, declare o critério como pendente de verificação e diga qual entrada resolveria.

## Contraste

Para 1.4.3 e 1.4.11, rode `scripts/contraste.py` com as duas cores em hexadecimal. Sem valores de cor, o item é pendente de verificação, não violação.