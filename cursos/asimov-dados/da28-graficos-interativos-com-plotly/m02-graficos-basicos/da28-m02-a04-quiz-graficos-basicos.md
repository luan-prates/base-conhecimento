---
tipo: material
curso: "Analista de Dados"
disciplina: "Gráficos Interativos com Plotly"
modulo: "Gráficos básicos"
aula: 4
titulo: "Quiz – Gráficos básicos"
duracao: ""
status: material
conteudo_id: 62966
video_id: ""
temas: []
---

# Quiz – Gráficos básicos

[Analista de Dados](../../00-analista-de-dados.md) › [Gráficos Interativos com Plotly](../da28-graficos-interativos-com-plotly.md) › [Gráficos básicos](da28-m02-graficos-basicos.md)

← [Pie Charts](../m02-graficos-basicos/da28-m02-a03-pie-charts.md) · [Boxplots e Histogramas](../m03-graficos-avancados/da28-m03-a01-boxplots-e-histogramas.md) →

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Para alterar o que é exibido quando o cursor passa sobre um elemento em um gráfico Scatter, você deve usar o parâmetro __________ e para modificar o texto exibido diretamente no gráfico, usa-se o parâmetro __________.**

- hover_text ; text_font
- hovertemplate ; textinfo
- hovermode ; textposition
- hover_data ; text_info

**2. Sobre os gráficos no Plotly: I. Em um Scatter Plot, o parâmetro ‘mode’ pode receber valores como ‘markers’, ‘lines’ ou ‘markers+lines’. II. Em um gráfico de barras (Bar Chart), é impossível empilhar as barras de diferentes séries. III. O boxplot apresenta a distribuição dos dados dividindo-os em quartis, com a linha do meio representando a mediana. IV. O histograma não permite a sobreposição de múltiplas distribuições no mesmo gráfico.**

- Todas são falsas
- Todas são verdadeiras
- I, II e III são verdadeiras; IV é falsa
- I e III são verdadeiras; II e IV são falsas

**3. O que o código abaixo faz? from plotly.subplots import make_subplots fig = make_subplots(rows=1, cols=2) fig.add_trace(go.Bar(y=[1, 4, 5], x=[6, 5, 2], marker_color='green'), row=1, col=1) fig.add_trace(go.Scatter(y=[5, 2, 3], x=[1, 3, 2], mode='markers'), row=1, col=2) fig.show()**

- Cria uma figura com dois gráficos sobrepostos no mesmo espaço, um de nuvem e um de pontos.
- Cria uma figura com um único gráfico que combina linhas e pontos na mesma área.
- Cria uma figura com dois gráficos idênticos de barras, um ao lado do outro.
- Cria uma figura com um gráfico de barras à esquerda e um gráfico de dispersão (pontos) à direita.

**4. O que acontece se um placeholder no hovertemplate do Plotly não tiver um valor definido? Considere o código abaixo: fig = go.Figure(data=[go.Scatter( x=[1, 2, 3, 4], y=[10, 11, 12, 13], hovertemplate="Esse valor custa R$%{y}, tamanho %{marker.size}" )]) fig.show()**

- O gráfico gera um erro e não é exibido
- O Plotly remove automaticamente qualquer placeholder sem valor
- O texto é exibido com o placeholder não resolvido (ex: “Esse valor custa R$10, tamanho %{marker.size}”)
- O placeholder ausente é substituído por None

**5. Em um gráfico de pizza (Pie Chart) no Plotly, qual parâmetro permite destacar uma das fatias da pizza, afastando-a ligeiramente do centro?**

- separate
- highlight
- explode
- pull

**6. Qual método deve ser utilizado para adicionar um novo gráfico a uma figura existente no Plotly?**

- fig.update_graph()
- fig.add_plot()
- fig.append()
- fig.add_trace()

**7. Qual a principal diferença entre os gráficos de tipo Scatter com mode=’markers’ e mode=’lines’?**

- O mode=’markers’ apresenta pontos no gráfico, enquanto o mode=’lines’ desenha linhas conectando os pontos
- O mode=’markers’ é usado para dados categóricos, enquanto o mode=’lines’ é usado apenas para dados numéricos
- O mode=’markers’ suporta personalização de cores, enquanto o mode=’lines’ não permite essa customização
- O mode=’markers’ não permite interação do usuário, enquanto o mode=’lines’ permite zoom e seleção

---

← [Pie Charts](../m02-graficos-basicos/da28-m02-a03-pie-charts.md) · [Boxplots e Histogramas](../m03-graficos-avancados/da28-m03-a01-boxplots-e-histogramas.md) →
