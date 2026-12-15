# Modelo de Avaliação Heurística no Figma

## Estrutura do arquivo

O arquivo tem quatro seções no canvas:

| Seção | Conteúdo |
|-------|----------|
| Avaliação Heurística | Documento teórico fixo: introdução, preparação, as 10 heurísticas, classificação do problema, relatório final, dúvidas comuns e referências. Não altere. |
| Templates | Os frames `Relatório individual` e `Seção`, que são a matéria prima do relatório. |
| Como usar o modelo | Passo a passo em oito etapas, feito para leitura humana. |
| Adicional | Variações de largura da seção e orientação para montar a apresentação final. |

## Anatomia da Seção

O relatório é montado duplicando o frame `Seção` da aba Templates, uma seção por tela avaliada.

```
Seção
├── Nome da tela            texto, substituído pelo nome real da tela
├── Gravidade               instância em posição absoluta, canto superior direito,
│                           com a maior gravidade da tela
├── Body
│   ├── Tela em validação   o print da interface, mais uma instância de Gravidade
│   │                       por achado, posicionada sobre o ponto do problema
│   └── Pontos de revisão   uma instância de Card por achado, em auto layout vertical
└── Line 2                  divisor
```

## Componentes

| Componente | Variantes | Uso |
|------------|-----------|-----|
| Gravidade | 0 a 4 | Marcador numérico. Usado no canto da seção e sobre o print. |
| Card | nome da heurística | Um por achado, dentro de Pontos de revisão. |
| Cabeçalho | fixo | Topo do frame `Relatório individual`. |

Para acrescentar um card, duplique um existente, aplique reset all changes e então troque a variante da heurística. Para acrescentar um marcador sobre o print, copie a instância de Gravidade do canto da seção, troque a variante e arraste até o ponto correspondente.

## Ordem de preenchimento

1. Abra sessão no arquivo com `create_session`, usando o `fileKey` do link.
2. Carregue a skill `figma-use` antes de qualquer escrita.
3. Duplique o frame `Seção` uma vez por tela em escopo, na ordem de navegação do usuário.
4. Substitua `Nome da tela` pelo nome real.
5. Substitua a imagem de apoio em `Tela em validação` pelo print da interface.
6. Crie um `Card` por achado em `Pontos de revisão`, na ordem dos achados.
7. Posicione um marcador `Gravidade` sobre o ponto exato de cada achado no print, na mesma ordem dos cards.
8. Ajuste o marcador de gravidade do canto da seção para a maior gravidade da tela.

## Invariantes

- Cada marcador sobre o print corresponde a exatamente um card, e cada card a exatamente um marcador.
- A ordem dos cards segue a ordem de leitura dos marcadores no print.
- `Pontos de revisão` usa auto layout e aceita cards ilimitados. Nunca corte um achado por falta de espaço.
- `get_metadata` e `get_design_context` só funcionam em arquivos de design. Em FigJam ou Slides, use `get_screenshot` ou peça prints.