---
tipo: material
curso: "Analista de Dados"
disciplina: "Gráficos Interativos com Plotly"
modulo: "Teste Final"
aula: 1
titulo: "Teste Final – Gráficos Interativos com Plotly"
duracao: ""
status: material
conteudo_id: 80228
video_id: ""
temas: []
---

# Teste Final – Gráficos Interativos com Plotly

[Analista de Dados](../../00-analista-de-dados.md) › [Gráficos Interativos com Plotly](../da28-graficos-interativos-com-plotly.md) › [Teste Final](da28-m04-teste-final.md)

← [Quiz – Gráficos avançados](../m03-graficos-avancados/da28-m03-a06-quiz-graficos-avancados.md)

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Questão: Considere as seguintes afirmações sobre os gráficos Mesh 3D: I. Permitem a criação de superfícies tridimensionais interativas que podem ser visualizadas de diferentes ângulos. II. O parâmetro opacity é utilizado para definir a transparência da superfície, facilitando a visualização. III. É impossível realizar a personalização de cores da malha utilizando códigos RGB. IV. Possuem aplicações práticas em mapeamento topográfico e simulações de superfícies matemáticas. Quais afirmações estão corretas?**

- Todas as afirmações.
- I, II e IV.
- Apenas I e III.
- II, III e IV.

**2. Questão: Analise o seguinte comando utilizado para ajustar a exibição de um gráfico de barras comparativo: fig.update_layout(barmode='stack') Qual é o efeito prático dessa configuração na visualização dos dados?**

- As barras serão exibidas lado a lado para comparação direta de valores individuais.
- As barras de diferentes séries serão sobrepostas com transparência.
- As barras serão empilhadas umas sobre as outras, facilitando a visualização da soma total.
- O gráfico será rotacionado automaticamente para o formato horizontal.

**3. Questão: Analise as afirmações abaixo sobre o módulo Plotly Express: I. É um módulo projetado para criar visualizações com menos linhas de código e sintaxe simplificada. II. Os criadores da biblioteca recomendam que iniciantes comecem por este módulo devido à facilidade de uso. III. Oferece uma capacidade de customização superior e mais controle que o método tradicional (graph_objects). IV. Permite a criação de gráficos complexos como matrizes de dispersão, animações temporais e mapas geográficos. Quais afirmações são verdadeiras?**

- I, II e IV.
- I, III e IV.
- Todas as afirmações.
- Apenas II e III.

**4. Os boxplots fornecem uma visão resumida da dispersão e centralidade dos dados através de quartis. Ao interpretar um boxplot, o que a linha central dentro da caixa representa?**

- O primeiro quartil, representando os 25% iniciais
- A média aritmética de todo o conjunto
- O valor máximo excluindo os outliers
- A mediana, que divide 50% dos dados

**5. O parâmetro mode em um Scatter Plot define como os pontos e conexões serão apresentados visualmente. Sobre esse parâmetro, selecione a afirmação correta:**

- O modo ‘lines+markers’ exibe simultaneamente os pontos e as linhas que os conectam.
- O modo ‘markers’ conecta obrigatoriamente todos os pontos com linhas pretas.
- O modo ‘lines’ exibe apenas os pontos individuais, ignorando tendências lineares.
- Se o parâmetro for omitido em gráficos com muitos pontos, o padrão será sempre ‘markers’.

**6. Gráficos de pizza são úteis para representar proporções de um total através de fatias. Complete o parâmetro no código abaixo que permite destacar uma fatia específica, afastando-a do centro do gráfico: go.Pie(labels=lab, values=val, ____=[0.1, 0, 0])**

- space
- explode
- offset
- pull

**7. O objeto principal da biblioteca Plotly é o Figure, que atua como um contêiner onde todos os elementos do gráfico são inseridos. Quais são os três atributos principais que compõem a estrutura de uma Figure?**

- Rows, Cols e Traces
- Data, Layout e Frames
- Markers, Lines e Text
- X, Y e Z

**8. Para criar múltiplos gráficos dentro de uma mesma figura, utiliza-se uma função específica para organizar a disposição em linhas e colunas. Preencha os espaços em branco no código abaixo para configurar uma visualização com 1 linha e 2 colunas: fig = make_subplots(____=1, ____=2)**

- width, height
- rows, cols
- x, y
- data, layout

**9. Histogramas 2D e Mapas de Calor (Heatmaps) permitem visualizar relações complexas, mas possuem diferenças fundamentais de aplicação. Qual a principal distinção entre eles em relação aos eixos X e Y?**

- O Heatmap serve apenas para contagens de frequência, enquanto o Histogram2d exige valores manuais.
- O Heatmap não permite a visualização de valores ausentes (None) em formato de matriz.
- O Histogram2d é ideal para variáveis contínuas, enquanto o Heatmap trabalha com variáveis categóricas ou discretas.
- O Histogram2d não suporta a detecção de outliers, ao contrário do Heatmap.

**10. Em gráficos do tipo Candlestick, utilizados para análise financeira, as cores das “velas” indicam o comportamento da cotação. O que caracteriza uma vela de cor vermelha nesse tipo de gráfico?**

- O preço de fechamento foi superior ao preço de abertura.
- O preço de abertura e o de fechamento foram exatamente iguais.
- O preço de fechamento foi inferior ao preço de abertura, indicando queda.
- O volume de negociações foi o maior registrado no período.

---

← [Quiz – Gráficos avançados](../m03-graficos-avancados/da28-m03-a06-quiz-graficos-avancados.md)
