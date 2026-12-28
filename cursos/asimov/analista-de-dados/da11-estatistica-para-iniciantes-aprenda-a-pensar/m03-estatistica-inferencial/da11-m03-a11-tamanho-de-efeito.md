---
tipo: material
curso: "Analista de Dados"
disciplina: "Estatística para iniciantes - aprenda a pensar como um analista"
modulo: "Estatística inferencial"
aula: 11
titulo: "Tamanho de efeito"
duracao: ""
status: material
conteudo_id: 71496
video_id: ""
temas: []
---

# Tamanho de efeito

[Analista de Dados](../../00-analista-de-dados.md) › [Estatística para iniciantes - aprenda a pensar como um analista](../da11-estatistica-para-iniciantes-aprenda-a-pensar.md) › [Estatística inferencial](da11-m03-estatistica-inferencial.md)

← [Testes não-paramétricos](../m03-estatistica-inferencial/da11-m03-a10-testes-nao-parametricos.md) · [Quiz – Estatística inferencial](../m03-estatistica-inferencial/da11-m03-a12-quiz-estatistica-inferencial.md) →

Material: <https://drive.google.com/file/d/1H0YGtej01-XPKnGZt8DFZ7jtWqGGgV3l/view?usp=sharing>

## Conteúdo

Tamanho de efeito é a medida que quantifica uma diferença estatística detectada por um teste. Enquanto o p-valor informa se há evidência suficiente para rejeitar a hipótese nula (ou seja, se o resultado é estatisticamente significativo), o tamanho de efeito responde à pergunta mais relevante para o analista: “qual o tamanho dessa diferença?”.

Em contextos de análise de dados, essa distinção é fundamental, pois com amostras grandes, como bases com milhares de observações, diferenças muito pequenas podem se tornar estatisticamente significativas, mas irrelevantes do ponto de vista prático ou estratégico pro negócio.

Os tamanhos de efeito podem ser separados em dois grupos:

I – aqueles que medem o grau de separação/diferença entre grupos, como ***d de Cohen*** e ***h de Hedges***.

II – aqueles que medem o grau de associação entre variáveis, como **eta quadrado (η²)** e ***r²*** presente em análises de correlação (tópico que será abordado em módulos futuros).

Para testes estatísticos entre duas amostras independentes – como no teste T -, uma das medidas mais utilizadas é o **d de Cohen**, que expressa a diferença entre médias em unidades de desvio padrão. De forma simplificada, calcula-se como a diferença entre as médias dividida pelo desvio padrão combinado dos grupos. Cohen sugere a interpretação da seguinte maneira:

- ***d* = 0,20:** efeito pequeno;
- ***d* = 0,50:** efeito moderado;
- **d = 0,80:** efeito grande.

Para tamanho de efeito em comparações entre mais de dois grupos – como em *oneway* ANOVA – podemos usar medidas como **eta quadrado (η²).** O **η²** indica a proporção da variabilidade da variável dependente (aquela cujas médias estão sendo comparadas entre grupos) que é explicada pela variável independente (aquela que está sendo usada para segmentar os grupos). Por exemplo:

Imagine que, ao comparar os preços médios entre modelos diferentes de veículos, o resultado do η² seja 0,15. Isso significa que “15% da variação observada nos preços dos veículos (variável dependente) pode ser explicada pela diferença de modelos (variável independente), enquanto os outros 85% se devem a outros fatores”.

Cohen também propôs valores de referência para a interpretação do eta ao quadrado:

- η² < 0,01: efeito pequeno;
- η² entre 0,02 e 0,06: efeito moderado;
- η² > 0,14: efeito grande.

Do ponto de vista do analista de dados, o uso de tamanho de efeito transforma a interpretação. Não basta dizer que “há diferença significativa entre os dados”; é necessário complementar indicando o quanto isso impacta. Isso eleva o nível do reporte, pois conecta estatística à tomada de decisão. Em resumo: p-valor responde se existe evidência de diferença, já o tamanho de efeito responde o quão relevante essa diferença é.

Em sequência, no projeto que iremos desenvolver, você irá aprender a como extrair o tamanho de efeito e outras métricas que já abordamos após realizar um teste estatístico, em poucas linhas de código, utilizando a biblioteca `Pingouin`.

---

← [Testes não-paramétricos](../m03-estatistica-inferencial/da11-m03-a10-testes-nao-parametricos.md) · [Quiz – Estatística inferencial](../m03-estatistica-inferencial/da11-m03-a12-quiz-estatistica-inferencial.md) →
