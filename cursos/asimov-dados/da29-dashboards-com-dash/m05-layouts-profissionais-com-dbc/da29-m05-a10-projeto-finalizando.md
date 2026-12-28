---
tipo: aula
curso: "Analista de Dados"
disciplina: "Dashboards com Dash"
modulo: "Layouts profissionais com DBC"
aula: 10
titulo: "Projeto – Finalizando"
duracao: "09:30"
status: transcrita
conteudo_id: 1786
video_id: "fb848d09-09ec-4b74-81c8-f3bc3bc498e3"
temas: []
---

# Projeto – Finalizando

[Analista de Dados](../../00-analista-de-dados.md) › [Dashboards com Dash](../da29-dashboards-com-dash.md) › [Layouts profissionais com DBC](da29-m05-layouts-profissionais-com-dbc.md)

← [Projeto – Estilização do menu lateral](../m05-layouts-profissionais-com-dbc/da29-m05-a09-projeto-estilizacao-do-menu-lateral.md) · [Quiz – 2](../m05-layouts-profissionais-com-dbc/da29-m05-a11-quiz-2.md) →

Material: <https://drive.google.com/file/d/1H3sGGjNUM-ASXB7fCuibI9gUohxcEA54/view?usp=sharing>

## Transcrição

**[00:00]** Beleza, então a última parte agora é a gente customizar os nossos gráficos. Então, a gente já tem um projeto com essa cara aqui. Lembrando que o nosso objetivo é isso, então eu tenho que criar aqui outros dois gráficos. São esses dois que faltam, um de gênero e um de dados em relação ao tempo e dispor dessa forma. Então, o que eu vou começar fazendo? Eu vou começar colocando esses dois gráficos aqui numa linha. Vou criar uma outra linha aqui que eu vou deixar em branco por enquanto e vou manter esse aqui no final. Então, volto para o código aqui e vou ter que trabalhar agora nessa segunda coluna aqui. Lembrem, é isso aqui. Então, o que eu quero aqui? Primeiro, eu vou colocar um dbc.row e eu vou ter três linhas. Então, eu vou colocar uma vírgula e vou replicar isso aqui mais duas vezes.

**[00:45]** Na primeira linha, eu vou ter três colunas. Eu vou colocar um dbc.col, eu vou replicar isso aqui outras três vezes e eu vou querer colocar sm igual a 4. Então, eu quero que todos esses componentes aqui sejam dispostos, cada um deles ocupando quatro das doze colunas disponíveis para o Dash. Vou colocar a vírgula e posso começar colocando meus gráficos aqui dentro. Então, eu vou colocar esse gráfico aqui e eu vou colocar esse gráfico aqui. Então, a gente não tem ainda o gráfico do gênero. Se a gente voltar aqui no projeto, o gráfico do gênero é o do meio. Então, eu já vou colocar ele aqui, apesar de não preencher. Então, ele vai ser um genderfig. E por último, eu vou colocar esse meu último gráfico aqui dentro dessa linha final.

**[01:33]** Eu vou replicar ele também aqui em cima e eu vou colocar um outro nome. Aqui eu vou chamar de income per date, per datefig. Então, está pronto. Eu vou salvar o meu projeto, vamos ver se deu algum erro. A princípio, não deu. A gente já tem uma disposição... Claro, não está a mesma coisa, porque esse gráfico ainda está com problema, eu não ajustei o layout dele, mas a gente, em tese, já tem essa disposição aqui. Então, eu espero que dê para entender o quão fácil foi a gente conseguir dispor os gráficos e os projetos, os componentes dessa forma, utilizando o layout que eu apresentei do Dash Bootstrap Components. Então, agora que a gente já finalizou, é hora de colocar isso aqui dentro dos callbacks. Então, eu vou precisar agora outputar mais dois gráficos.

**[02:20]** O primeiro deles seria o genderfig e o próximo seria o income per datefig. Eu vou copiar esse último aqui e vou substituir por income per datefig. Então, a gente tem isso, eu vou salvar, só que eu acho que vai dar algum problema, porque eu não tenho o output do gráfico aqui. Não, não deu nenhum problema, por enquanto. Então, vamos lá. O que eu preciso fazer agora? Primeiro, eu preciso copiar essa mesma operação que eu fiz aqui para poder tratar os dados do gênero. Então, eu tenho aqui o gênero agora. E lembrem, o que a gente vai fazer aqui? Toda vez que eu atualizar qualquer um desses componentes aqui, ele vai passar para mim quais são as cidades selecionadas aqui, através de uma lista, e qual a variável que foi selecionada aqui, através da variável.

**[03:09]** Então, eu vou criar umas variáveis de teste, só para eu ir depurando com vocês e a gente poder ver o resultado. Então, eu vou rodar tudo isso aqui de cima, aliás, daqui para cá, vou importar o meu conjunto de dados para poder ter na memória, vou limpar e vou ficar utilizando o Jupyter aqui para depurar o meu código. Então, eu vou definir essas duas variáveis aqui e vamos começar a rodar. O que eu quero agora? É um dfGender. Então, eu vou fazer a mesma operação que eu tinha feito antes e eu vou ficar com um DataFrame nesse formatinho aqui, um DataFrame que acumula todas as operações, ele vai somar todas as vendas feitas por pessoas do sexo feminino ou pessoas de sexo masculino e vai colocar nessa variável aqui. E aí, por último, eu precisaria só fazer um agrupamento por data, porque eu também quero fazer.

**[04:00]** E aí, por último, eu só precisaria fazer um agrupamento por data. Então, eu vou substituir isso aqui por Date. E um detalhe importante é, quando eu faço um agrupamento de uma só coluna, eu não preciso passar uma lista, como eu estou passando aqui. Então, eu vou deletar esses colchetes para passar diretamente aqui o Date. Ele é útil quando eu quero fazer agrupamentos por várias colunas, como é o caso aqui. Então, eu vou colocar a operação toFrameDate e eu vou só trocar o nome do DataFrame para Income, dfIncome e aqui eu vou colocar dfIncomeTime. Então, eu tenho isso feito e agora eu preciso criar o meu novo conjunto aqui, o meu novo figure, que eu vou chamar de FigGender. Vou dizer que meu Y é o Gender e eu vou querer que a variável Y dessa vez, ela seja o MainVariable, ok?

**[04:50]** E, por último, eu vou fazer só um Color para a gente ter uma leve separação na cidade. Eu vou deletar aqui o Orientation e eu vou dizer que eu quero que o BarMode seja igual a Group. Quero agrupar essas operações. Então, se eu devolver agora o Gender aqui, lembrem, as respostas aqui, eles têm que casar com a ordem na qual os Outputs estão aqui. Então, o Gender foi passado por terceiro, esse meu Figure, o Gender, também tem que ser em terceiro. E aí, por último, eu vou pegar e vou replicar esse meu Px.Bar aqui e vou chamar ele de FigIncomeDate e ele vai ser esse DataFrame novo que a gente acabou de fazer. E aqui o meu DefGender também tem que casar com o DataFrame que eu estou passando para o meu conjunto de dados.

**[05:39]** E aqui eu vou dizer que o meu Y vai ser igual... Aliás, o meu X vai ser igual ao Date e aqui o meu Y vai ser igual a MainVariable. Eu não vou fazer separação de cor, não vou passar esses parâmetros adicionais, vou simplesmente querer uma barrinha ao longo do tempo. A princípio é isso, e aí, por fim, eu vou devolver essa última Figure na posição 4, para casar com a ordem na qual eles foram passados. Eu vou executar o meu projeto, vamos ver se tem algum problema. A princípio deu, ele está dizendo que tem dois Y aqui, realmente tem. Então, eu vou deletar aqui esse Y, vamos rodar de novo. A princípio rodou, eu vou atualizar o meu projeto, ele está dando um outro errinho.

**[06:25]** Ele está dizendo que ele não consegue fazer a seleção de cor aqui, porque não tem essa informação no gênero. Então, eu preciso passar isso aqui em lista, fazer o agrupamento também do ponto de vista da cidade. Então, salvo, volto para cá, atualizo, mais um erro. Está dizendo que o X não está no DataFrame, ProductLine, City, GrossIncome, mas eu recebeu o Date. Então, provavelmente eu passei o DataFrame errado aqui. Agora sim, vamos atualizar, e aí está feito. A gente já tem a disposição, só que ela não está correta ainda. Reparem que os tamanhos estão um pouco errados. Então, a última coisa que falta é a gente ajustar as cores e o tamanho. O que eu vou fazer?

**[07:10]** Se vocês repararem aqui, eu estou para os DataFrames de cima, todos eu estou aplicando 200 de altura e estou aplicando as mesmas configurações aqui de layout. Então, em vez de replicar isso aqui mais quatro vezes, eu poderia fazer de uma outra forma um pouquinho mais eficiente. Seria o seguinte, eu vou iterar, dizendo que para cada figure, dentro de uma lista de figures que eu passar, ou seja, eu vou passar FigCity, FigPayment, FigGender e FigIncomeDates, todos esses aqui eu quero que ele aplique uma única operação. Ou seja, eu quero que a fig, no caso, esta fig na qual estou iterando, tenha estes parâmetros aqui. E essa fig final vai ter seus parâmetros próprios, porque ela vai ter uma altura diferente.

**[07:59]** Então, reparem que ao atualizar a gente já tem um tamanho bem próximo desse tamanho daqui. E a última coisa que falta é utilizar a biblioteca que eu comentei com vocês no começo desse projeto, que a gente faria a alteração das cores do nosso projeto. Então, eu vou voltar aqui e eu precisaria colocar um trechinho de código adicional. Seria from-bootstrap-templates, que é uma biblioteca à parte. Sugiro que vocês instalem com pip3-install. Eu vou carregar o template, usando aqui o load-figure-template, e eu vou passar um mint, que é o mesmo que eu estou passando aqui. Eu passo a stringzinha, e ao fazer isso, eu posso simplesmente, no meu template aqui embaixo, colocar template igual a mint. Vou salvar e vamos ver o que acontece.

**[08:44]** Ele já trocou todas as cores. Então, olha que simples. Automaticamente, por fazer isso, a gente já tem o resultado conforme o esperado aqui. Tem só um probleminha que as cores aqui não estão iguais. Isso acontece porque eu deixei as minhas variáveis de teste aqui. Então, eu vou salvar, vou atualizar, e agora sim a gente chegou em um projeto com essa cara aqui. Então, espero que vocês tenham conseguido compreender como eu utilizei o layout para dispor os componentes da forma como eu quis, e utilizei alguns componentezinhos CSS para definir distância entre os componentes, algumas cores, tamanho das fontes. Qualquer dúvida que tenha ficado nesse projeto, ou mesmo nesse módulo, já sabe, né? Deixe nos comentários, entre em contato com a gente, que a gente está aí para ajudar. Forte abraço e até o próximo módulo.

---

← [Projeto – Estilização do menu lateral](../m05-layouts-profissionais-com-dbc/da29-m05-a09-projeto-estilizacao-do-menu-lateral.md) · [Quiz – 2](../m05-layouts-profissionais-com-dbc/da29-m05-a11-quiz-2.md) →
