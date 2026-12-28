---
tipo: aula
curso: "Analista de Dados"
disciplina: "Modelos Não Supervisionados"
modulo: "Os modelos de aprendizado não supervisionado"
aula: 2
titulo: "KMeans na prática"
duracao: "06:20"
status: transcrita
conteudo_id: 1992
video_id: "9d758ee0-387f-44ae-8ab0-ae5449b0f8cb"
temas: []
---

# KMeans na prática

[Analista de Dados](../../00-analista-de-dados.md) › [Modelos Não Supervisionados](../da23-modelos-nao-supervisionados.md) › [Os modelos de aprendizado não supervisionado](da23-m01-os-modelos-de-aprendizado-nao.md)

← [Apresentação do curso – Aprendizado não supervisionado](../m01-os-modelos-de-aprendizado-nao/da23-m01-a01-apresentacao-do-curso-aprendizado-nao.md) · [Como o algoritmo de KMeans funciona?](../m01-os-modelos-de-aprendizado-nao/da23-m01-a03-como-o-algoritmo-de-kmeans-funciona.md) →

Material: <https://drive.google.com/file/d/1WqC2DVJD1ZEkNE5sDrOrXLQtgDuGKkjF/view?usp=sharing>

## Transcrição

**[00:00]** Eu já quero começar com vocês trabalhando direto no código, com o primeiro modelo de aprendizado não supervisionado, que leva o nome de K-Means Clustering. Então, o que eu fiz? Eu já saí importando as bibliotecas padrão, que a gente sempre usa em alguns projetos de Machine Learning. Pandas como PD, numpy como NP, matplotlib.pyplot como PLT e seaborn como SNS. E aqui eu só fiz uma troca de estilo, usando plt.style.use, só pra ter um design nos meus plots um pouquinho mais adequado com o tema que eu estou utilizando do Jupyter, que ele é escuro. Então, vamos lá. O que eu vou começar fazendo? Eu vou criar alguns conjuntos de dados, que eles são bolinhas dispostas ao longo de um eixo x e y. Então, vai ter uma variável x e uma variável x1 e x2, são duas variáveis.

**[00:48]** E essas duas variáveis vão se dispor ao longo de um plano, e dependendo de onde elas estiverem, a gente vai ter um cluster associado pra ela. Eu vou criar alguns dados forjados, e eu quero ver se o meu modelo automaticamente consegue detectar os clusters dela, sem eu passar que cluster é, simplesmente jogando x pra ela. Então, vamos fazer isso aqui, que visualmente vai ficar mais claro. Eu vou importar aqui, from scikit-learn.datasets, importar a função makeBlobs. A gente já utilizou isso outras vezes. E eu vou criar os meus dados aqui, usando a seguinte função makeBlobs. Eu vou passar 200 pontos, que é o que eu quero, usando o parâmetro nSamples. Duas features, ou seja, eu quero x1 e x2. Eu quero quatro centroides, que vocês vão perceber que esse nBlobs, ele vai criando vários pontinhos e vários locais com quatro classes diferentes.

**[01:41]** E eu quero que o primeiro centroide tenha desvio padrão 2, isso aqui eu passo standard deviation pro meu cluster, 2, 1, 1 e 2. E esse random state serve pra que, se vocês executarem esse mesmo código da casa de vocês, o resultado seja o mesmo que o meu. Então, eu vou visualizar o meu conjunto de dados, eu tenho aqui as variáveis x1 e x2. Lembrem, a gente tem uma coluna com esse x1 e outra coluna com o x2. A gente tem 200 linhas, então o formato desse meu conjunto de dados, na verdade aqui ele é uma tupla. Então, vamos pegar o primeiro valor. E aqui eu vou perguntar o shape dele. Dá um 200 por 2, como esperado. E eu vou visualizar o meu conjunto de dados usando fig, a x igual a plt.subplot, se eu passei um tamanho aqui de 15 por 6.

**[02:29]** E eu vou usar aqui um plt.scatter, eu vou pegar o primeiro elemento dessa tupla do meu conjunto de dados, porque se vocês lembrarem, o primeiro conjunto é a combinação de x1 e x2, e o segundo é as classes na qual cada pontinho pertence. Então, eu vou usar isso aqui pra pintar o meu dado. Então, eu peguei a primeira linha, o x1 no caso, todas as linhas da primeira coluna, todas as linhas da segunda coluna, e o parâmetro c, que vai ser a classe, a cor, ela vai ser o segundo elemento da minha tupla dos dados. Ao executar isso aqui, eu tenho 4 clusters. Esse cluster aqui do canto, esse outro cluster aqui, esse aqui e o último cluster. Se vocês repararem, tanto este cluster quanto este cluster, ele está menos disperso.

**[03:16]** Provavelmente, eles são esses dois aqui na qual o desvio padrão é 1. Esses outros dois aqui, tem desvio padrão 2. Agora, eu quero, só utilizando os valores dos dados, x, prever automaticamente a que classe pertence. Então, eu vou vir aqui e vou importar o meu k-means. Então, do scikit-learn.cluster, a gente vai acessar um outro módulo agora, eu vou importar o k-means. Agora, eu vou instanciar o k-means e aqui eu preciso passar um parâmetro cluster, número de cluster, eu quero classificar com 4. E k-means.fit, eu quero só passar os meus dados de training.

**[04:05]** O parâmetro aqui é clusters com s, desculpa, número de clusters. Então, o modelo foi treinado, eu poderia acessar dentro do modelo k-means.clustercenters, ele vai me dizer todos os centroides de cada cluster. Então, a gente vai estudar isso aqui com mais calma daqui a pouquinho. O que esse modelo fez? Ele encontrou qual seria o ponto central de cada um desses 4 clusters, me deu nessas localizações aqui. Então, muito provavelmente a gente vai ter um cluster onde ele detectou que existe um centro aqui, um cluster que tem um centro aqui, outro cluster que tem um centro aqui e o último aqui. E todos os pontos são destinados àquele cluster, pertencem àquele cluster, em função de qual cluster mais próximo eles se encontram.

**[04:50]** Então, esse ponto aqui está mais próximo desse, esse ponto aqui está mais próximo desse e assim por diante. E esses clusters são localizados pelos centroides deles. Cada um dos nossos pontos ele classificou já com os labels dele, que ele assume que é. Vamos visualizar isso aqui? Então, para isso eu coloquei um códigozinho aqui relativamente simples. Eu vou criar dois subplots ao longo de uma linha. Então, linha 1 e linha 2. Eu quero que eles compartilhem o eixo y, por isso eu passei o parâmetro share y e o tamanho da figura é 20 por 6. No primeiro eixo eu vou plotar o que o k-means acha que os valores são. Então, eu plotei aqui a x1.scatter dos meus dados, do x1 e do x2. E vocês vão perceber que essa linha e essa linha, a única diferença entre eles é aqui é a label real e aqui é a label que o meu modelo acha que pertence.

**[05:45]** Então, se vocês perceberem, o meu modelo ele identificou um cluster aqui, enquanto o original estava aqui. O meu modelo identificou um outro aqui, um outro aqui e um outro aqui. Os únicos pontos de diferença, se a gente perceber, são alguns pontinhos aqui, na qual houve uma certa superposição e o modelo não ficou com muita certeza. Mas na grande essência, esse modelo foi capaz de encontrar quais são os pontos centrais desses clusters e automaticamente detectar que ponto faz pertência a qual. Então, na próxima aula vamos entender um pouquinho da lógica por trás, como o modelo faz para chegar nessas conclusões.

---

← [Apresentação do curso – Aprendizado não supervisionado](../m01-os-modelos-de-aprendizado-nao/da23-m01-a01-apresentacao-do-curso-aprendizado-nao.md) · [Como o algoritmo de KMeans funciona?](../m01-os-modelos-de-aprendizado-nao/da23-m01-a03-como-o-algoritmo-de-kmeans-funciona.md) →
