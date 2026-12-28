---
tipo: material
curso: "Analista de Dados"
disciplina: "Visualização de Dados com Matplotlib"
modulo: "Criando gráficos com Matplotlib"
aula: 5
titulo: "Quiz – Criando gráficos"
duracao: ""
status: material
conteudo_id: 72472
video_id: ""
temas: []
---

# Quiz – Criando gráficos

[Analista de Dados](../../00-analista-de-dados.md) › [Visualização de Dados com Matplotlib](../da09-visualizacao-de-dados-com-matplotlib.md) › [Criando gráficos com Matplotlib](da09-m02-criando-graficos-com-matplotlib.md)

← [Plots Especiais](../m02-criando-graficos-com-matplotlib/da09-m02-a04-plots-especiais.md) · [Teste final – Visualização de Dados com Matplotlib](../m03-teste-final/da09-m03-a01-teste-final-visualizacao-de-dados-com-matplotlib.md) →

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Ao utilizar o comando fig, ax = plt.subplots(), o que ocorre com as variáveis fig e ax devido ao conceito de “desempacotamento de tuplas”?**

- A variável fig recebe o título do gráfico e ax recebe os dados do eixo X.
- A função retorna uma tupla onde fig é associada ao objeto da figura e ax ao objeto (ou lista) de eixos.
- Ambas as variáveis tornam-se listas vazias até que o usuário adicione dados com o comando plt.plot.
- O Python ignora a primeira variável e associa todos os dados à segunda.

**2. Qual é a principal utilidade do gráfico do tipo Boxplot (Diagrama de Caixa)?**

- Substituir o gráfico de linhas quando os dados possuem apenas dois pontos de medição.
- Gerar uma sequência de números aleatórios para preencher lacunas em tabelas.
- Criar uma moldura retangular ao redor de textos e títulos para destacá-los.
- Mostrar a distribuição de dados, permitindo visualizar a média (ou mediana), os quartis e como os valores estão espalhados.

**3. No método de orientação a objetos do Matplotlib, qual é a função da “Figure” (Figura)?**

- É a função responsável por definir apenas a cor e o estilo das linhas do gráfico.
- É o nome dado aos dados numéricos que são importados da biblioteca NumPy.
- É o comando utilizado exclusivamente para salvar o gráfico como uma imagem.
- É a “caixa imaginária” ou tela invisível que serve como o elemento superior que conterá todos os eixos e dados.

**4. Se um analista deseja focar em uma parte específica do gráfico, limitando o intervalo visualizado (efeito de “zoom”), quais métodos ele deve aplicar ao objeto do eixo?**

- set_xlabel() e set_ylabel().
- tight_layout() e figsize().
- plt.scatter() e plt.hist().
- set_xlim() para definir os limites do eixo X e set_ylim() para os limites do eixo Y.

**5. Para que uma legenda seja exibida corretamente identificando diferentes séries de dados em um gráfico, quais passos devem ser seguidos?**

- Deve-se utilizar o método set_title() passando o nome da legenda como argumento principal.
- É necessário definir o parâmetro label dentro do método de plotagem e, em seguida, chamar o método ax.legend().
- Basta usar cores diferentes para cada linha, e o Matplotlib cria a legenda automaticamente.
- É preciso aumentar o tamanho da figura com o parâmetro figsize para que a legenda apareça no canto.

---

← [Plots Especiais](../m02-criando-graficos-com-matplotlib/da09-m02-a04-plots-especiais.md) · [Teste final – Visualização de Dados com Matplotlib](../m03-teste-final/da09-m03-a01-teste-final-visualizacao-de-dados-com-matplotlib.md) →
