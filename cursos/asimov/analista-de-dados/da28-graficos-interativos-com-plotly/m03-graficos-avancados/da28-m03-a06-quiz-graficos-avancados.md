---
tipo: material
curso: "Analista de Dados"
disciplina: "Gráficos Interativos com Plotly"
modulo: "Gráficos avançados"
aula: 6
titulo: "Quiz – Gráficos avançados"
duracao: ""
status: material
conteudo_id: 62967
video_id: ""
temas: []
---

# Quiz – Gráficos avançados

[Analista de Dados](../../00-analista-de-dados.md) › [Gráficos Interativos com Plotly](../da28-graficos-interativos-com-plotly.md) › [Gráficos avançados](da28-m03-graficos-avancados.md)

← [Plotly Express](../m03-graficos-avancados/da28-m03-a05-plotly-express.md) · [Teste Final – Gráficos Interativos com Plotly](../m04-teste-final/da28-m04-a01-teste-final-graficos-interativos-com-plotly.md) →

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Sobre os gráficos 3D no Plotly: I. O Mesh3d permite criar superfícies tridimensionais que podem ser visualizadas e rotacionadas em diferentes ângulos. II. Para criar um Mesh3d, é necessário especificar apenas os valores X e Y, pois o Z é calculado automaticamente. III. O Mesh3d é ideal para visualizar a topografia de terrenos quando os valores representam latitude, longitude e altura. IV. Não é possível alterar a cor de um gráfico Mesh3d pois ele usa um esquema de cores fixo.**

- Todas são verdadeiras.
- I, II e III são verdadeiras; IV é falsa.
- I, III e IV são verdadeiras; II é falsa.
- I e III são verdadeiras; II e IV são falsas.

**2. Analise o seguinte trecho de código e determine o que ele faz: import plotly.express as px df = px.data.iris() fig = px.scatter(df, x="sepal_width", y="sepal_length", color="species", marginal_y="violin", marginal_x="box", trendline="ols") fig.show()**

- Cria um gráfico de barras mostrando a largura e o comprimento médios das sépalas para cada espécie.
- Cria um histograma 2D comparando a largura e o comprimento das sépalas para diferentes espécies.
- Cria um gráfico de dispersão com os dados de largura e comprimento das sépalas, colorido por espécie, com distribuições tipo violino no eixo y, boxplot no eixo x e uma linha de tendência.
- Cria um gráfico de dispersão (scatter) simples com os dados de largura e comprimento das sépalas, colorido por espécie.

**3. Sobre o Plotly Express: I. O Plotly Express é uma simplificação do módulo principal do Plotly, que permite criar gráficos com menos linhas de código. II. Utilizando o Plotly Express, não é possível criar animações em gráficos. III. O Plotly Express permite a criação de gráficos como scatter, bar, box, e heatmap. IV. Para usar o Plotly Express, é necessário importá-lo separadamente do módulo principal do Plotly.**

- Todas são verdadeiras.
- I e III são verdadeiras; II e IV são falsas.
- I e IV são verdadeiras; II e III são falsas.
- I, III e IV são verdadeiras; II é falsa.

**4. Para criar um gráfico candlestick com o Plotly, você precisa fornecer os valores de __________, __________, __________, e __________ para cada ponto no tempo.**

- entrada, saída, topo, base
- início, fim, máximo, mínimo
- início, fim, mediana, desvio padrão
- abertura, fechamento, máxima, mínima

**5. Em um gráfico de candlestick, o que representa uma caixa de cor verde?**

- Um dia em que o preço de fechamento foi menor que o preço de abertura.
- Um dia em que o preço de fechamento foi maior que o preço de abertura.
- Um dia em que o preço de fechamento foi igual ao preço de abertura.
- Um dia em que o volume de negociação foi acima da média.

**6. Qual a principal diferença entre utilizar o módulo graph_objects do Plotly e o módulo Plotly Express?**

- O graph_objects só funciona com dados numéricos, enquanto o Plotly Express funciona com dados categóricos.
- O Plotly Express oferece uma sintaxe mais simplificada com menos linhas de código, mas com menor controle sobre a customização, enquanto o graph_objects oferece mais controle sobre os elementos do gráfico.
- O graph_objects é mais recente e substituiu o Plotly Express, que está obsoleto.
- O graph_objects é adequado apenas para gráficos simples, enquanto o Plotly Express é usado para gráficos complexos e animações.

**7. Analise o seguinte trecho de código e determine qual será o resultado da sua execução: import plotly.graph_objects as go fig = go.Figure() fig.add_trace(go.Candlestick( x=df['date'], open=df['apple.open'], high=df['apple.high'], low=df['apple.low'], close=df['apple.close'] )) fig.show() Observação: O Plotly define automaticamente as cores das caixas de alta e baixa no gráfico.**

- Um gráfico de linha mostrando a evolução do preço das ações da Apple ao longo do tempo.
- Um heatmap mostrando a relação entre as datas e os preços das ações.
- Um gráfico de candlestick onde dias de alta são representados por caixas de uma cor e dias de baixa por caixas de outra cor, definidas automaticamente pelo Plotly.
- Um gráfico de boxplot mostrando a distribuição dos preços de abertura, máxima, mínima e fechamento.

**8. Qual é a principal diferença entre um histograma 2D e um mapa de calor (heatmap) no Plotly?**

- O histograma 2D não permite a visualização de valores vazios, enquanto o mapa de calor permite mostrar valores ‘None’.
- O histograma 2D trabalha com três dimensões, enquanto o mapa de calor trabalha com duas dimensões.
- O histograma 2D utiliza variáveis contínuas e mostra a contagem de junções, enquanto o mapa de calor utiliza valores categóricos/discretos.
- O histograma 2D é usado apenas para dados financeiros, enquanto o mapa de calor é usado para dados estatísticos.

---

← [Plotly Express](../m03-graficos-avancados/da28-m03-a05-plotly-express.md) · [Teste Final – Gráficos Interativos com Plotly](../m04-teste-final/da28-m04-a01-teste-final-graficos-interativos-com-plotly.md) →
