---
tipo: aula
curso: "Analista de Dados"
disciplina: "Gráficos Interativos com Plotly"
modulo: "Gráficos básicos"
aula: 2
titulo: "Bar Charts"
duracao: "04:07"
status: transcrita
conteudo_id: 1593
video_id: "977b88cf-2174-4132-addf-19260cf70113"
temas: []
---

# Bar Charts

[Analista de Dados](../../00-analista-de-dados.md) › [Gráficos Interativos com Plotly](../da28-graficos-interativos-com-plotly.md) › [Gráficos básicos](da28-m02-graficos-basicos.md)

← [Scatter Plots](../m02-graficos-basicos/da28-m02-a01-scatter-plots.md) · [Pie Charts](../m02-graficos-basicos/da28-m02-a03-pie-charts.md) →

Material: <https://drive.google.com/file/d/1lkAZJxeWYnjdJ2nNrmSvW91y2Lau6wm6/view?usp=sharing>

## Transcrição

**[00:00]** Vamos estudar um pouquinho agora sobre o bar charts, que a gente já utilizou na primeira aula, especificando um pouco dos conceitos básicos do Plotly, mas agora um pouco mais em detalhes. Então, de novo, eu importei aqui o nosso Plotly.graphobjects como goal e eu criei uma lista com três animais, girafas, macacos e tigres, e eu quero mostrar para vocês num gráfico de barras a contagem desses três animais em dois zoológicos diferentes, no Rio Grande do Sul e São Paulo. Então, para isso, eu vou, de novo, instanciar aqui uma figure, vamos lá, goal.figure. Dessa vez, em vez de utilizar o webtrace, eu vou utilizar o data e vamos passar uma lista contendo goal.bar, que é o objeto que a gente vai utilizar para criar gráficos de barra e ele precisa de um x, de um y e de um name, para que fique especificado, porque eu vou colocar múltiplos gráficos aqui em cima.

**[00:49]** Então, o x vai ser animais, o y, eu vou passar uma lista com três valores diferentes, vamos supor que eu tenha 20 girafas, 120 macacos e 15 tigres, nossa, 20 girafas é muito girafa, então 5 girafas, 3 girafas, sei lá, 6 tigres. E, para um segundo zoológico aqui, eu tenha 1 girafa, 40 macacos e 2 tigres. Então, eu executei, aqui faltou o fig.show e aí está lá, a gente tem agora uma contagem desses animais em zoológicos diferentes, só que ele está marcado como trace0, trace1, eu vou substituir isso aqui por name, então eu vou dizer que isso aqui é o zoo de São Paulo, que provavelmente deve ser maior do que o zoológico do Rio Grande do Sul, então está aqui, agora ficou marcadinho certinho e uma funcionalidade interessante do Plotly é que a gente pode clicar nossos valores e desabilitar eles, então aqui eu estou isolando, mostrando apenas o zoológico de São Paulo, ou poderia fazer o contrário, aqui desabilitando e mostrando só o do Rio Grande do Sul, e se eu coloco o cursor em cima, ele me mostra os valores que ele está apresentando para cada um deles, eu poderia vir aqui também, da mesma forma aqui embaixo, ou dar zoom nisso aqui, como eu já havia comentado anteriormente.

**[02:07]** Uma outra funcionalidade legal que os gráficos de barra tem é que a gente pode empilhar eles, então em vez de dispor eles lado a lado, como está sendo mostrado aqui, eu poderia pegar fig. Usar o método updateLayout e dizer que eu quero que o layout desses nossos dois gráficos, ele seja alocado de uma forma do barMode ser igual a um stack. Reparem que agora os gráficos foram empilhados, a gente tem essa quantidade de uma a uma e a gente consegue até ver com mais clareza quem possui uma quantidade maior, qualquer relação entre essas duas também. Aqui, utilizando os mesmos conceitos, eu criei um outro gráfico de barras aleatórias, com valores e itens, e eu quero mostrar para vocês como é que a gente faz para estilizar esses elementos, como é que eu faço para trocar a cor deles, ou mesmo trocar a cor de um deles só. Então, eu poderia vir aqui e criar uma lista com as cores que eu gostaria que esses gráficos tivessem, então eu vou criar uma lista de cores, eu vou colocar aqui a cor, que é uma cor do plot.ly, também está disponível na documentação, na parte de cores, que é o light gray.

**[03:10]** E como eu tenho um, dois, três, quatro, cinco elementos, eu vou multiplicar essa lista por cinco. Se vocês não conhecem essa técnica do Python, a gente está replicando esse mesmo valor e criando uma lista com o mesmo valor de tamanho 5. E eu vou passar essa lista como o argumento do atributo markerColor, aqui faltou um R, markerColor. Então, todos eles ficaram com a mesma cor e se eu quero destacar alguém, por exemplo, vamos supor que eu queira destacar o elemento B aqui, eu poderia vir e simplesmente alterar, nessa minha lista, o elemento 1 e eu vou colocar uma cor, por exemplo, um blue. Então, reparem agora que o segundo elemento ficou em destaque. Então, essa é uma alternativa que a gente tem nos gráficos de barra para poder estilizar eles.

**[03:58]** Então é isso, em essência os gráficos de barra são bem simples, vocês podem explorar outras funcionalidades na documentação e qualquer dúvida deixe nos comentários.

---

← [Scatter Plots](../m02-graficos-basicos/da28-m02-a01-scatter-plots.md) · [Pie Charts](../m02-graficos-basicos/da28-m02-a03-pie-charts.md) →
