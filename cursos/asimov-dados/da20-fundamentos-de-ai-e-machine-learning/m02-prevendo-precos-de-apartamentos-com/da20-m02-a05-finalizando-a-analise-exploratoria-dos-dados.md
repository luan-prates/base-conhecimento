---
tipo: aula
curso: "Analista de Dados"
disciplina: "Fundamentos de AI e Machine Learning"
modulo: "Prevendo preços de apartamentos com Machine Learning"
aula: 5
titulo: "Finalizando a análise exploratória dos dados"
duracao: "07:00"
status: transcrita
conteudo_id: 1927
video_id: "77730089-2059-483b-bd61-513bc3949465"
temas: []
---

# Finalizando a análise exploratória dos dados

[Analista de Dados](../../00-analista-de-dados.md) › [Fundamentos de AI e Machine Learning](../da20-fundamentos-de-ai-e-machine-learning.md) › [Prevendo preços de apartamentos com Machine Learning](da20-m02-prevendo-precos-de-apartamentos-com.md)

← [Análise exploratória dos dados](../m02-prevendo-precos-de-apartamentos-com/da20-m02-a04-analise-exploratoria-dos-dados.md) · [Correlação](../m02-prevendo-precos-de-apartamentos-com/da20-m02-a06-correlacao.md) →

Material: <https://drive.google.com/file/d/1-8weX1aN-ua3VGBGLWjNuFamtkFwv7aK/view?usp=sharing>

## Transcrição

**[00:00]** Agora vamos dar continuidade à análise dos nossos dados. A próxima coisa que a gente poderia fazer é olhar do ponto de vista global dos nossos dados se tem informação faltando, porque se vocês lembrarem, o nosso conjunto de dados é bem grande. A gente tem um conjunto de 7 mil imóveis que tiveram sido alugados em abril de 2019. Para isso, eu vou utilizar o método DataFrame, no caso do EF, .info. O método .info me dá uma visão geral sobre as minhas colunas. Ele diz aqui cada coluna desse meu conjunto de dados. Tem a coluna preço e diz qual a contagem de valores nulos que ele tem, ou seja, se tem alguma informação faltando dentro desse conjunto de dados, apareceria aqui. No caso, não. Todos eles, ele diz que têm 7.228 dados não nulos.

**[00:47]** Isso significa que a gente não precisa tratar isso, que eventualmente pode acontecer de vocês perderem dados no processo de capturas. E aqui o tipo desses dados. A gente tem dados inteiros para todos esses valores. A gente não tem valores fracionários. Eu tenho valores fracionários na latitude e na longitude. E o tipo da propriedade, tipo de negociação e distrito, eu tenho strings, que o Pandas, ele coloca o objeto quando a gente tem strings. Se vocês perceberem que apareceu eventualmente algum objeto e alguma coluna que deveria ser numérica, provavelmente tem algum erro nela e vocês vão ter que investigar. Outro método interessante do Pandas para a gente avaliar os dados é utilizar o ponto describe. Então, ele dá uma visão geral também.

**[01:33]** Ele pega cada uma das colunas e calcula várias estatísticas para a gente. Então, a gente tem aqui a contagem de todas elas. A gente tem a média. Então, os preços em média ficam em R$3.000 de São Paulo. O desvio padrão desse conjunto de dados. Então, o desvio padrão está em R$3.500, ou seja, é uma variância bem grande. O valor mais barato que a gente encontrou foi R$480 e o valor mais caro foi R$50.000 por mês. Aqui o valor dos condomínios. Aqui eu tenho o valor dos tipos, dos conjuntos de quartos, banheiros e assim por diante. Então, isso aqui nos dá uma visão geral, estatística sobre todos os dados, o que a gente pode esperar. Para ser sincero, eu não gosto de utilizar muito isso, porque daqui a pouco pode acontecer de a gente estar trabalhando com conjuntos de dados que têm 70 features.

**[02:22]** Cada uma dessas tem um nome, como eu comentei anteriormente, chamado feature. Essa aqui é uma das informações que vai ajudar o nosso modelo a ser inteligente e fazer as produções deles. Então, se eu tenho muitas features, essas tabelas gigantescas aqui não me dizem muitas coisas, pelo menos não para mim humano. Mas, se a gente colocar o método defrent.hist, e eu vou colocar aqui bins igual a 30 e vou aumentar o tamanho da figura, eu tenho uma informação que é bem legal. Ela me dá a distribuição de cada um desses dados. Então, isso aqui são histogramas. Histogramas nada mais são do que gráficos que nos dizem como estão distribuídos os nossos valores. Então, aqui eu tenho um gráfico para cada uma das features. Eu tenho o preço, eu tenho o condomínio, o size, como eu comentei anteriormente, e como estão distribuídos os valores.

**[03:10]** Então, por exemplo, para a variável preço, a maioria dos imóveis se encontra aqui embaixo. Mas, como eu disse anteriormente, isso aqui tem uma cara de distribuição exponencial, da mesma forma como a renda. Então, o que significa? Que eu tenho muitos apartamentos a valores baixos e poucos apartamentos com valores altíssimos. Por isso que a minha média e o meu desvio padrão ficaram daquele jeito. Eu tenho aqui até 10 mil, devo ter praticamente 98% dos valores e alguns pouquinhos aqui depois, acima de 10 mil. E a grande maioria concentrada aqui entre zero e 2 mil reais. Aqui o valor dos condomínios. Então, os condomínios estão situados aqui em média a 3 mil, 300 reais, eu diria, porque aqui o valor de 2 mil já está com pouco valor.

**[03:57]** O tamanho e a metragem deles. Todos eles estão abaixo de 100 metros quadrados, situando aqui entre 30 e 60 metros quadrados, provavelmente. Quantidade de quartos, a maioria dos quartos, 2 quartos, 1 quarto, depois 3 quartos, 4 e vai reduzindo. Tem alguns exemplos aqui até com 10 quartos, talvez. Terei que até ver. Posso tirar essa conclusão aqui vindo do Describe. Então, vamos ver, por exemplo, o Rooms. É, tem um apartamento com 10 quartos. Absurdo. Quantidade de banheiros, também tem 8 banheiros aqui, mas a grande maioria com 2 banheiros e 1 banheiro. Uma suíte, é a grande maioria. Estacionamento, 1, uma vaga no caso. Se possui ou não possui elevador, eu acho que 60% deles não possui elevador, os outros 30% possuem. Aqui, eu diria que está em torno de uns 70%, 80% não está mobiliado, enquanto que os outros 20%, 30% estão.

**[04:49]** Nesse conjunto de dados, metade, metade tem, não tem piscina. E aqui, todos eles, eu acho que não tem nenhum deles que é novo. Por quê? Porque estão para aluguel. Então, aqui a gente tem uma primeira conclusão interessante sobre esse conjunto de dados, que é, essa variável não vai ajudar o meu modelo a tomar nenhuma decisão. Por quê? Porque todas elas são iguais. Então, se eu passar informação novo, como todos os imóveis não são novos, essa informação é inútil para o meu modelo. Então, no futuro, eu vou ter que lembrar de tirar ela fora, para não atrapalhar o modelo no processo de aprender ele. Aqui, informação de latitude e longitude, que nos diz muita coisa, pelo menos para... Pelo menos a gente não... Eu, pelo menos, não tenho muito conhecimento de geografia de São Paulo, mas pode ser que o modelo utilize isso para alguma coisa.

**[05:37]** Uma curiosidade que eu tenho é se tem casas, então, como é que eu poderia fazer isso? Aqui, a gente não apareceu o property type, porque ele só consegue criar histogramas de gráficos com valores. Então, lembrem, aqui de cima, que esses três aqui, o distrito, o tipo de negociação e o tipo de propriedade, não aparecem. Então, uma pergunta que eu posso fazer. Existem casas sendo alugadas aqui ou é tudo apartamento? Então, venho aqui, seleciono a coluna que eu quero investigar e eu gosto de utilizar o value counts, que ele vai me dar uma contagem de todas as aparições que tiveram ali. No caso, ele só viu apartamentos. Ele tem 7.228 apartamentos. Ou seja, a variável property type também não vai ser útil para o modelo, porque ele não vai conseguir fazer nada com ela, porque tudo é apartamento.

**[06:23]** Outra dúvida importante é os bairros. Então, dei um value count. Se reparem que a gente tem 94 bairros diferentes em São Paulo, onde esses três aqui são os que têm maior quantidade de apartamentos, são os mais densos, populacionalmente falando. Moca, Moema e Vila Mariana. São os três. Morumbi em quarto, Cambuci em quinto. E a última variável interessante que a gente tem aqui é analisar como se correlacionam todos os valores. Então, o conceito de correlação, eu não apresentei para vocês agora, mas eu deixei para a próxima aula que eu tenho uma imagenzinha que eu acho que fala muito bem sobre isso.

---

← [Análise exploratória dos dados](../m02-prevendo-precos-de-apartamentos-com/da20-m02-a04-analise-exploratoria-dos-dados.md) · [Correlação](../m02-prevendo-precos-de-apartamentos-com/da20-m02-a06-correlacao.md) →
