---
tipo: material
curso: "Analista de Dados"
disciplina: "Visualização de Dados Avançada com Seaborn"
modulo: "Estilização de gráficos"
aula: 2
titulo: "Teste final – Visualização de Dados com Seaborn"
duracao: ""
status: material
conteudo_id: 62965
video_id: ""
temas: []
---

# Teste final – Visualização de Dados com Seaborn

[Analista de Dados](../../00-analista-de-dados.md) › [Visualização de Dados Avançada com Seaborn](../da10-visualizacao-de-dados-avancada-com-seaborn.md) › [Estilização de gráficos](da10-m03-estilizacao-de-graficos.md)

← [Estilização](../m03-estilizacao-de-graficos/da10-m03-a01-estilizacao.md)

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Qual linha de código corrige este erro: “ValueError: The dataset ‘flights’ must be pivoted before using heatmap”? flights = sns.load_dataset("flights") sns.heatmap(flights) # Erro aqui**

- sns.heatmap(flights["passengers"])
- flights = flights.pivot("year", "month", "passengers")
- flights = flights.dropna()
- sns.heatmap(flights, cmap="viridis")

**2. Complete o código para criar um gráfico de barras da contagem de clientes por gênero no dataset “tips”: sns.________(x="sex", data=tips) plt.show()**

- histplot
- catplot
- countplot
- barplot

**3. Qual comando altera a paleta de cores padrão dos gráficos para tons de azul?**

- sns.set_palette("Blues")
- sns.palette("coolwarm")
- sns.set_style("blue")
- sns.color_palette("blue")

**4. Qual função do Seaborn é usada para carregar um dataset exemplo (como “tips” ou “flights”) diretamente da biblioteca?**

- sns.import_dataset()
- sns.load_dataset()
- sns.example_dataset()
- sns.get_dataset()

**5. Qual gráfico é ideal para comparar a média de uma variável numérica entre diferentes categorias (ex: renda média por região)?**

- sns.barplot()
- sns.lineplot()
- sns.boxplot()
- sns.violinplot()

**6. Qual estilo do Seaborn deixa o fundo do gráfico totalmente branco, sem grades?**

- sns.set_style("ticks")
- sns.set_style("darkgrid")
- sns.set_style("dark")
- sns.set_style("white")

**7. Você quer que os valores numéricos apareçam dentro das células de um heatmap. Qual parâmetro deve ser ativado?**

- cmap="viridis"
- colorbar=False
- annot=True
- linewidths=2

**8. Você quer visualizar a distribuição de idades em um dataset usando um gráfico que combine barras e uma curva suave. Qual função do Seaborn é mais adequada?**

- sns.histplot(kde=True)
- sns.scatterplot()
- sns.barplot()
- sns.boxplot()

**9. Na função sns.boxplot(), qual parâmetro é usado para dividir os dados em subgrupos baseados em uma variável categórica adicional (ex: ‘sex’), representando cada grupo com cores distintas no gráfico?”**

- group
- hue
- col
- split

**10. Qual parâmetro do sns.histplot() controla o número de divisões (barras) no histograma?**

- alpha
- kde
- bins
- color

---

← [Estilização](../m03-estilizacao-de-graficos/da10-m03-a01-estilizacao.md)
