---
tipo: aula
curso: "Analista de Dados"
disciplina: "Gráficos Interativos com Plotly"
modulo: "Gráficos avançados"
aula: 1
titulo: "Boxplots e Histogramas"
duracao: "07:30"
status: transcrita
conteudo_id: 1595
video_id: "47e82069-95bb-4cc0-bedb-7beb2a7160d4"
temas: []
---

# Boxplots e Histogramas

[Analista de Dados](../../00-analista-de-dados.md) › [Gráficos Interativos com Plotly](../da28-graficos-interativos-com-plotly.md) › [Gráficos avançados](da28-m03-graficos-avancados.md)

← [Quiz – Gráficos básicos](../m02-graficos-basicos/da28-m02-a04-quiz-graficos-basicos.md) · [Histogram2d e Heatmaps](../m03-graficos-avancados/da28-m03-a02-histogram2d-e-heatmaps.md) →

Material: <https://drive.google.com/file/d/1lkAZJxeWYnjdJ2nNrmSvW91y2Lau6wm6/view?usp=sharing>

## Transcrição

**[00:00]** Agora eu vou entrar um pouquinho na parte do Plotly referente aos gráficos estatísticos, que se vocês entrarem na documentação dele, plotly.com.py, são todos os que estão aqui. Existem muitos gráficos estatísticos que permitem que a gente entenda a cara dos nossos dados de um ponto de vista mais metódico e cientista, e são ferramentas essenciais para analista de dados. E toda e qualquer pessoa que vá participar de um projeto que quer entender da melhor forma possível que tipo de dado, qual é a distribuição dos dados que tem na mão. Então a gente vai começar essa aula aqui trabalhando com os histogramas e com os boxplot, e depois a gente vai ver outras variações e outros tipos de gráficos. Então para isso eu vou criar aqui um conjunto de dados aleatórios que vão permitir que a gente analise eles melhor do ponto de vista dos histogramas.

**[00:47]** Então para isso eu importei aqui o nosso já conhecido plotly.graphobjects como goal e o numpy como np. E eu vou criar uma variável aleatória aqui x que eu vou chamar de np.random.randn, vou criar 500 valores deles, então estão criados. E vou criar aqui a nossa já conhecida figure, vou colocar aqui figure igual a goal.figure. E o data dessa vez vai ser um goal ponto, e aí em vez de bar, pi, como a gente já viu, eu vou acessar o histogram e vou passar um x. Ele é super simples, só falta aqui a gente dar um goal.fig.show, vamos ver se tem algum probleminha. Tinha que ter passado x igual a x, e aí ele plotou para a gente um histograma.

**[01:33]** Se vocês não estão acostumados com histograma, o histograma ele é um tipo de gráfico focado em estatística que ele pega a nossa variável aqui, que é x, que neste caso aqui ela está distribuída mais ou menos assim, entre menos 3 e 3. E ele vai empilhando quantas vezes apareceram valores nesses intervalos. Então, por exemplo, se eu coloco meu cursor aqui, o intervalo que a gente está analisando é o intervalo de menos 1,5 até menos 1,4. E apareceram 19 valores, que é esse terceiro valor que aparece aqui quando eu coloco meu cursor. Então isso aqui é um histograma que vai mostrar onde é que estão concentrados os valores. Então aqui nesse meio, onde a gente tem o zero, a gente praticamente tem a maior quantidade de valores. Eu tenho 44 ocorrências, 46, 40, 45.

**[02:20]** E esse gráfico aqui tem essa cara porque ele foi tirado de uma distribuição aleatória normal utilizando NumPy. O gráfico de histograma é isso. Ele é importante para que a gente veja a cara que um conjunto de dados nossos tem e como está a distribuição deles ao longo de um eixo x. Eu poderia também pegar esse mesmo variável x1 e eu vou fazer o mesmo valor que a gente fez anteriormente, ou seja, NumPy.random.random e vou somar 1. E aí eu poderia querer comparar como é que estão duas distribuições de dados, como é que elas se comportam. E aí é muito legal a gente conseguir visualizar isso quando a gente consegue colocar as duas distribuições dessas variáveis num mesmo gráfico para ver a sobreposição das duas. E isso pode ser muito facilmente feito utilizando aqui o nosso goal.figure.

**[03:08]** Eu vou adicionar um trace com goal.histogram x0, que seria esse valor que a gente fez aqui, no caso x. E aqui eu vou passar um x1. Se eu plotar desse jeito, reparem que a coisa ficou um pouco difícil de ver. Até dá para entender que a variável x1, que no caso é a vermelha, ela está um pouquinho mais à direita do que a variável x normal. Por quê? Porque a gente somou esse 1 aqui quando a gente começou a criar esses valores aleatórios. Para melhorar um pouquinho isso, eu poderia adicionar o fig.updateLayout, passar o barMode overlay. Então, o overlay vai permitir que eu sobreponha as duas, só que mesmo assim agora a variável que foi plotada depois está em cima da que foi plotada antes. Então, eu poderia pegar para os dois trace e dar um fig.updateTrace e passar uma opacidade de 75%.

**[03:56]** Então, reparem que agora a gente tem as duas variáveis sobrepostas e eu consigo até ver por trás da vermelha como é que está a azul. Então, essas são as principais funções de histogramas. Histogramas são muito úteis para analisar conjuntos de dados. E existe um outro tipo de forma de visualizar distribuições de dados, que são os boxplots. Boxplots são tipos de gráficos muito conhecidos na estatística que têm algum padrãozinho para representar como é que os dados estão distribuídos. Então, para mostrar isso, eu copiei uma célula lá de cima e criei duas variáveis que a gente vai analisar. Uma variável tem 50 valores tirados de uma distribuição normal e eu subtraí um desse valor.

**[04:42]** Ou seja, essa variável aqui vai estar um pouco mais à esquerda do meu conjunto de dados e essa aqui um pouquinho mais à direita. Eu vou copiar essa célula aqui de cima, colar aqui embaixo, vou tirar isso aqui e vou substituir o go.histogram por go.box. E vou trocar aqui o meu y agora, não é mais x, por y0 e essa aqui de cima, essa aqui de baixo, por y1. Vou executar as duas células e a gente tem agora um histograma. Ele ficou um pouquinho achatadinho, não ficou muito bom de ver. Então, eu vou pegar a minha fig e vou dar um update layout, altura 600 e ela ficou um pouquinho mais larga. Então, da mesma forma como a gente conseguia ver como é que nossos dados estão distribuídos com o histograma, o boxplot apresenta uma outra forma de apresentar a mesma informação.

**[05:34]** Então, o que ele está me dizendo? O que essa caixinha significa? O boxplot sempre vai ser dessa forma, ele vai ter uma linha, uma linha horizontal aqui, depois uma caixinha no meio, depois uma outra linha até aqui em cima. Da base dessa linha aqui da junção até a base da caixa, vai estar concentrado 25% dos nossos dados. Do início da caixa até essa linha que divide a caixa no meio, a gente tem mais 25%. Daqui pra cá mais 25% e daqui pra cá mais 25%. Então, ele mostra como estão distribuídos nossos dados se a gente fosse fracionando eles de 25 em 25. Essa linha aqui representa a mediana dos nossos dados, ou seja, qual que é o valor central do nosso conjunto de dados. Então, a gente criou 50 valores distribuídos normalmente entre menos 2, menos 3, mais ou menos, que é o ponto esquerdo da distribuição normal, até mais 3 e ele representou dessa forma aqui.

**[06:26]** E esse valor aqui, reparem que a gente somou 1, então a mediana dele está um pouquinho acima do 1 e esse mediano aqui está um pouquinho abaixo de 1. A gente poderia ir repetindo isso aqui várias vezes, como a gente está tirando valores aleatórios, eles vão mudando um pouquinho com o tempo, mas em essência a cara desses dados é essa. Então, é pra isso que serve um boxplot, é uma outra forma de a gente conseguir representar a distribuição dos nossos dados, só que tem mais informação aqui. Então, dependendo do que a gente quer visualizar, como a gente quer visualizar os dados, o boxplot pode ser até mais útil às vezes do que o histograma. E a gente poderia plotar esse mesmo gráfico aqui de forma horizontal, só bastava substituir aqui, em vez de Y, eu vou colocar X. E a gente tem uma representação horizontal dos dados. Eu particularmente gosto mais do horizontal, porque fica mais claro de ver aqui onde estão os valores e os dados não ficam tão achatados, porque em geral a gente tem mais largura na tela do que altura.

**[07:18]** Então, é isso. Esses são dois dos principais tipos de gráficos para visualização de dados. Nas apostilas tem mais exemplos de como utilizar o boxplot e o histograma, mas eu espero que tenha ficado claro essa essência. Então, até a próxima aula.

---

← [Quiz – Gráficos básicos](../m02-graficos-basicos/da28-m02-a04-quiz-graficos-basicos.md) · [Histogram2d e Heatmaps](../m03-graficos-avancados/da28-m03-a02-histogram2d-e-heatmaps.md) →
