---
tipo: aula
curso: "Analista de Dados"
disciplina: "Automatizando Excel"
modulo: "Curso Completo"
aula: 6
titulo: "Gráfico de barras"
duracao: "08:09"
status: transcrita
conteudo_id: 1682
video_id: "bd60c8cc-00f4-445c-8fb0-763f7003db95"
temas: []
---

# Gráfico de barras

[Analista de Dados](../../00-analista-de-dados.md) › [Automatizando Excel](../da36-automatizando-excel.md) › [Curso Completo](da36-m01-curso-completo.md)

← [Gráfico de linhas](../m01-curso-completo/da36-m01-a05-grafico-de-linhas.md) · [Quiz 1 – Automatizando Excel](../m01-curso-completo/da36-m01-a07-quiz-1-automatizando-excel.md) →

Material: <https://drive.google.com/file/d/1TvzCMo7BoomVxodS91HLSYVanbT09kXC/view?usp=sharing>

## Transcrição

**[00:00]** Pessoal, para fechar agora, eu quero apresentar como construir gráficos de barra. Então, a lógica vai ser bem semelhante aqui no line chart. Vou até passar um pouquinho mais rápido por cima de cada uma delas. Então, para começar aqui, eu vou abrir o arquivo de bar chart que eu criei anteriormente. Vamos colocar aqui o workbook, para variar, e o openpyxl.chart. Eu vou importar agora o bar chart e o reference, diferente como importava aqui o line chart e o reference. Eu vou copiar essas duas células aqui para a gente criar uma planilha do zero e, seguindo a mesma lógica, que eu acabei deletando sem querer, seguindo a mesma lógica, eu venho aqui embaixo e eu vou copiar... Aliás, eu vou copiar outros valores aqui, que eu vou chamar de rows. Vamos colocar aqui number, batch1 e batch2. Eu vou criar alguns gráficos de barras usando tanto batch1 quanto batch2.

**[00:48]** Beleza. Então, sigo a mesma lógica de antes também. Eu vou inserir cada um desses elementos na minha sheet, iterando sobre eles para cada linha no meu linhas. Aqui, em vez de ter uma lista de listas, a gente tem uma lista de tuplas, mas não muda nada, no fim das contas. Então, a gente insere todos esses valores na planilha e eu vou simplesmente salvá-la aqui no fim. Então, vou executar tudo isso aqui. Ele salvou. Nesse caso aqui, ele leva o nome de bar.xls. Eu vou fechar o antigo, que era o line. Aqui já está ficando um pouco bagunçado com essa pasta, mas acho que vocês acompanharam até agora, não vai ser um problema. Então, a gente tem aqui agora a nossa planilha criada do zero para lidar com esses valores. Beleza. Vamos voltar aqui. Como é que a gente cria agora um gráfico de barras nele?

**[01:34]** A primeira coisa que a gente precisa fazer, da mesma forma como na aula de line, era criar aqui um chart1, como sendo bar chart, e eu vou dizer que ele vai ter o tipo de coluna. Ou seja, esse tipo col permitiria que ele tenha um empilhamento vertical dos meus valores. A outra possibilidade seria eu colocar um bar. O bar seria horizontal. Mas isso aqui vocês podem consultar com mais detalhes na documentação, pesquisando por bar chart, principalmente entrando aqui, colocando esses valores ali no canto. Beleza. O que a gente faz agora? Então, eu tenho o chart type. Eu vou colocar agora o title dele e eu vou setar também os títulos do meu eixo x e do meu eixo y, da mesma forma como eu fiz anteriormente lá no line chart. Então, eu coloquei aqui um chart bar chart, test number, sample length.

**[02:23]** Vamos supor que seja aqui um comprimento de alguma variável de amostra, de algum estudo aqui. O valor em si não é tão importante, porque a gente está trabalhando mais com exemplo. O que eu faço agora? Eu preciso especificar a minha referência. Então, quem vai ser a referência aqui? Eu vou abrir de novo os nossos valores. Eu vou querer originalmente trabalhar com esses valores aqui, batch1 e batch2. Então, a lógica da construção da referência vai ser idêntica a como a gente fez anteriormente. Eu vou passar aqui um reference, contendo a minha worksheet. Vamos passar aqui a coluna mínima como sendo 2. Ele vai começar aqui. A minha linha como sendo 1. Então, ele começa na célula B1 e ele vai até a célula linha 7, coluna 3. Coluna 3 é aqui e aqui.

**[03:08]** Então, ele faz essa seleção aqui e diz que esses são os valores dos meus dados. Da mesma forma como eu fiz antes, só que eu levo o nome de data. A única diferença é que agora a gente precisa trabalhar também com a categoria especificada. A categoria, vamos supor que ela seja esses números aqui. Isso aqui vai diferenciar desses valores observados aqui. Vamos supor que sejam, sei lá, vários exemplos de amostras científicas. Então, eu teria um gráfico de base onde eu queria colocar como é que estão dispostos tanto o batch1 quanto o batch2. Então, isso aqui seriam as nossas categorias. Para isso, o que a gente faz? Eu venho aqui e crio uma segunda variável, aliás, que vai ser a categoria e ele só tem uma especificação de coluna. Ele diz aqui, coluna 1, linha mínima 2 até a 7. Então, aqui estão os valores. Essa é a seleção que eu fiz. Para que serve isso? Que eu venho aqui agora no meu chart1 e eu venho colocar e digo, chart1.addData, vou passar aqui o meu data, tá?

**[04:01]** E eu vou dizer que eu quero que o titles, titles from data, de novo, vai ser igual a true. A única diferença agora é que eu também vou passar um setCategories. E aqui eu vou passar esse meu cats, ok? Então, agora eu adiciono esse meu gráfico dentro da minha planilha e eu vou salvar a minha planilha. Então, ao executar tudo isso aqui, eu posso fechar, abrir de novo e reparem que agora a gente tem um gráfico de barras, da mesma forma como eu comentei, as barras são verticais. Aqui eu tenho os meus valores, o sample length, como sendo esse número, 2, 3, 4, e assim por diante.

**[04:47]** E aqui eu tenho os valores pré-estabelecidos, ou seja, 10 e 30, para essa primeira observação aqui, 10 e 30, 40 e 60, 40 e 60 e assim por diante. Então, as categorias serviram para a gente separar aqui eles no eixo X e os valores crescem ao longo do eixo Y, disposto dessa forma, baseado nessa segunda seleção dos dados que eu passei. Deixa eu mostrar agora umas pequenas variações dos gráficos de barra. Então, dentro do Python, a gente tem um módulo que já vem por padrão, chamado copy. Então, eu vou utilizar o copy, aqui, from copy, e a gente vai importar o deep copy. Para que serve fazer uma cópia utilizando o deep copy? Porque eu quero pegar esse gráfico aqui, que já tem tudo pronto, a partir daqui, eu só gostaria de fazer algumas alterações em alguns elementos pontuais.

**[05:35]** Então, em vez de ter que reescrever tudo isso, eu vou só pegar e copiar ele e alterar algumas outras coisas. Aí vocês podem perguntar, mas eu não poderia só vir aqui e colocar, por exemplo, chart2 igual a chart1 e sair alterando o chart2.tyton e assim por diante, coisas assim? A resposta é não, porque o Python, em alguns casos, quando a gente faz esse tipo de definição aqui, ele não faz uma cópia pura, ele utiliza do que a gente chama de ponteiro. A gente já trabalhou com o C, deve ter ouvido esse conceito em algum lugar, que ele aponta para o endereço na memória onde o chart1 está. Então, toda alteração que eu faço aqui, ele, na verdade, também está alterando o chart1, porque esse objeto aqui não é único por si só, ele não é uma cópia à parte. Então, em alguns casos, é interessante a gente utilizar também aqui o DeepCopy, como é o caso, para garantir que o chart2 e o chart1 sejam 100% independentes.

**[06:27]** Essa é a estratégia que vocês vão ver na documentação deles e o porquê disso aqui está sendo colocado é essa. Beleza? O que eu vou alterar agora? Eu vou trocar o tipo, em vez de usar o col, eu vou usar o var, vou trocar o title, vou colocar agora que ele é um horizontal bar chart e eu vou adicionar agora esse chart2 no meu gráfico. Colocar chart2 e ele começa com um G10. Vou executar isso aqui, vamos ver a alteração que eu fiz. Então, aqui a gente já tem agora como trabalhar com dois tipos de gráficos diferentes, como eles estão posicionados, como é que eles funcionam, como é que a gente pode fazer para trocar os valores entre si. Na documentação vão ter muitos outros exemplos de como lidar com isso, mas, em essência, esse aqui é o coração dos dados, é como a gente faz essa troca. Beleza? Então, espero que tenham entendido os conceitos que a gente apresentou até aqui, como fazer, acho que, grande manipulação de dados do Excel dentro do Python.

**[07:19]** Tem algumas coisas que não foram abordadas ainda, como formatação condicional, tabela pivotada, são coisas mais avançadas que eu acho que eu vou deixar para um projeto futuro, porque eu acredito que, a partir daqui, você já tem capacidade de poder desempenhar uma série de tarefas e começar a automatizar processos dentro da empresa de vocês, ou no dia a dia, enfim, isso aqui é bem poderoso e bem útil. Eu já utilizei muitos anos essa biblioteca, trabalhando numa gestora do mercado financeiro, fazia uma série de operações lá dentro, precisava gerar alguns relatórios para o resto da equipe poder acessar através de Excel e não tocava um único botão dentro do Excel, apertava, dá para rodar um script em Python, ele fazia tudo para a gente, as coisas ficaram bem mais simples depois. Dá um pouco de trabalho no começo, mas eu garanto que, no longo prazo, isso aqui vale muito mais a pena. Beleza? Qualquer dúvida que tenha ficado até aqui, entre em contato com a gente, que a gente está aí para ajudar.

**[08:06]** Forte abraço e até a próxima aula.

---

← [Gráfico de linhas](../m01-curso-completo/da36-m01-a05-grafico-de-linhas.md) · [Quiz 1 – Automatizando Excel](../m01-curso-completo/da36-m01-a07-quiz-1-automatizando-excel.md) →
