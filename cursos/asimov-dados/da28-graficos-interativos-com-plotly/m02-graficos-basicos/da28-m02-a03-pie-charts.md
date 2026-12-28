---
tipo: aula
curso: "Analista de Dados"
disciplina: "Gráficos Interativos com Plotly"
modulo: "Gráficos básicos"
aula: 3
titulo: "Pie Charts"
duracao: "04:49"
status: transcrita
conteudo_id: 1594
video_id: "c3126e9d-7468-4bc9-8246-cfc8254f495b"
temas: []
---

# Pie Charts

[Analista de Dados](../../00-analista-de-dados.md) › [Gráficos Interativos com Plotly](../da28-graficos-interativos-com-plotly.md) › [Gráficos básicos](da28-m02-graficos-basicos.md)

← [Bar Charts](../m02-graficos-basicos/da28-m02-a02-bar-charts.md) · [Quiz – Gráficos básicos](../m02-graficos-basicos/da28-m02-a04-quiz-graficos-basicos.md) →

Material: <https://drive.google.com/file/d/1lkAZJxeWYnjdJ2nNrmSvW91y2Lau6wm6/view?usp=sharing>

## Transcrição

**[00:00]** E o último tipo de gráfico mais básico que eu quero apresentar para vocês é o gráfico de pizza. Para isso eu criei aqui duas listas, uma contendo valores de três tipos de gases e aqui alguma informação numérica referente a ele. Poderia ser, sei lá, a concentração que eu estou vendo desses gases em um certo ambiente ou em certo experimento. Então eu criei aqui uma figure vazia e eu vou passar o nosso já conhecido atributo data. Eu vou dessa vez utilizar o go.py, que é o elemento que nos Estados Unidos eles chamam de gráfico de torta. Seria essa visualização deles e aqui no Brasil eu pelo menos aprendi como gráfico de pizza. Ele precisa de duas coisas, as labels, ou seja, o nome de cada um deles e os valores. E esses valores aqui internamente o Plotly e qualquer outra biblioteca de visualização de dados, ele calcularia qual percentual que esse valor individual representa do total e destacaria um pedacinho da pizza para apresentar esse gráfico aqui.

**[00:59]** Então reparem que aqui a gente tem essa concentração e ele automaticamente colocou, ou seja, a gente coloca o cursor em cima e ele mostra para a gente a quantidade que ele está vendo e a representação percentual frente ao total. Então o mais importante desse gráfico é a gente precisa aprender como customizar ele. Tem muitas formas diferentes de customizar, vocês podem querer cores diferentes, vocês podem querer que aqui apareçam coisas diferentes. Então eu vou mostrar uma a uma aqui todas as principais. E para isso a gente vai utilizar o nosso já conhecido fig.updateLayout. Vamos começar com hoverInfo, que seria o que eu quero que apareça quando eu coloco o meu cursor em cima. Então da forma como está, está aparecendo o percentual. Vamos supor que eu gostaria que aparecesse o label, não mais esse percentual.

**[01:46]** Então eu colocaria label aqui. Aqui eu peço desculpas, no caso do updateLayout eu tive um erro porque esse método aqui, esse atributo não é pertinente ao updateLayout, é updateTrace. Então quando eu coloco o meu cursor em cima, ele aparece para a gente aqui o label, não mais aquele valor que estava aparecendo, o label mais o percentual. Eu poderia, como eu estava utilizando lá no scatter, começar a colocar uns mais aqui. Então vamos colocar um label mais percento, por exemplo. Então posso colocar isso, posso ir agregando outros elementos. Outra informação interessante é que a gente pode trocar o textInfo. Então vamos colocar o value. Então reparem que agora em vez de ter o percentual, a gente teve o valor em si. Eu poderia também colocar label. Claro que não faz muito sentido, porque ela já está aparecendo aqui. Ou trocar e colocar o percento, qual percentual que isso aqui significa.

**[02:32]** Ou até mesmo colocar value mais percento. Vai aparecer uma junção dos dois. Ou label mais percento, value mais label. Isso aqui, vocês fiquem à vontade para somar e concatenar o que vocês quiserem. Eu também tenho a opção de aumentar a fonte. Então vamos colocar textFontUnderlineSize. Vamos passar o valor 20, então a gente cresceu bem esse valor. Vamos colocar o valor 10, a gente manteve o valor normal. 15 eu acho que seria um valor bom. Não, ficou um pouquinho grande demais. Talvez um 12, vamos ver. É, 12 ficou adequado. Também tem essa possibilidade. Posso ainda estar atualizando para cada um desses markers. Ou seja, marker é sempre a forma que o Plotly vê esse gráfico de forma individual. Então eu vou acessar aqui o marker, vou passar um dicionário. Vou passar aqui um dicionário contendo cores.

**[03:19]** E vamos colocar uma lista de cores. Vamos colocar green, vamos colocar um RGB qualquer aqui. Vamos colocar blue e vamos colocar pink, por exemplo. E aqui é colors, não color. Então reparem que ali ele colocou as cores que eu especifiquei aqui. Vocês podem trocar por todas as cores que quiserem ou mesmo acessar aquela base de cores da documentação do Plotly. E o último detalhe interessante que eu acho desse método é que a gente pode destacar algum valor se a gente quiser chamar atenção. E aí para isso a gente viria aqui no go.py e eu acessaria o atributo pool. E eu digo para ele qual deles eu quero destacar. Então no caso, se eu quiser destacar o gás carbônico, ele é 0, 1, 2. Ele é o terceiro no caso. Então vamos colocar que eu quero destacar em 20%. E os outros eu quero que o destaque seja 0.

**[04:04]** Então está lá. No caso aqui ele foi o nitrogênio. Ah não, desculpa, ele destacou realmente aqui o gás carbônico. Ele está um pouquinho fora, para mim pareceu diferente. E esse valor aqui ele vai até, eu acho que vai até 1, se não me engano. Olha, ele destaca super bem. Como se ele aumenta, ele vai mais longe do que isso. Vamos botar o valor 2. Ah não, ele destaca só até 1, que é o máximo que ele vai. Então 0,2 a gente já tem um bom destaque ali. E reparem que eu poderia inclusive até atualizando o tamanho das fontes e destacar ainda mais o gás carbônico utilizando aqui o marker. Então é isso. Espero que tenham compreendido esses gráficos mais básicos. Na próxima aula eu vou começar a explicar para vocês já como utilizar os gráficos estatísticos, que eu acho que é a minha parte preferida e muito útil para quem trabalha com ciência de dados. Então até a próxima.

---

← [Bar Charts](../m02-graficos-basicos/da28-m02-a02-bar-charts.md) · [Quiz – Gráficos básicos](../m02-graficos-basicos/da28-m02-a04-quiz-graficos-basicos.md) →
