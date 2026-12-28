---
tipo: aula
curso: "Analista de Dados"
disciplina: "Matemática para Análise de Dados"
modulo: "Probabilidade e estatística"
aula: 4
titulo: "Distribuições de probabilidade"
duracao: "07:22"
status: transcrita
conteudo_id: 1901
video_id: "39f40361-e58a-490c-a1e3-ad32ee5d7d0e"
temas: []
---

# Distribuições de probabilidade

[Analista de Dados](../../00-analista-de-dados.md) › [Matemática para Análise de Dados](../da21-matematica-para-analise-de-dados.md) › [Probabilidade e estatística](da21-m04-probabilidade-e-estatistica.md)

← [Lei dos grandes números](../m04-probabilidade-e-estatistica/da21-m04-a03-lei-dos-grandes-numeros.md) · [Independência de eventos e probabilidade condicional](../m04-probabilidade-e-estatistica/da21-m04-a05-independencia-de-eventos-e-probabilidade.md) →

Material: <https://drive.google.com/file/d/1bdyGk4Urf4sPggfAQa9lGNPPkeUVVqdC/view?usp=sharing>

## Transcrição

**[00:00]** Vamos discutir um pouquinho agora sobre o conceito de distribuição de probabilidades. Então a gente estava estudando os processos aleatórios e a gente viu que eles geram resultados. E dentro de um processo aleatório, que eu vou colocar a letrinha P aqui, existe internamente, às vezes a gente não tem acesso a isso, mas na sua essência existe, um conjunto de todos os resultados possíveis. Aqui R1, R2 e assim por diante. A gente já viu anteriormente que a gente disse que a probabilidade de um resultado 1, ela é escrita nessa anotação aqui, um P de um R1. E se a gente pegar e abrir toda a análise desse processo, a gente poderia chegar numa coisa que a gente chama que seria uma distribuição de probabilidades.

**[00:53]** Esse é um conceito extremamente importante. Entendam ele de verdade. Se não entenderem por essa aula, não acharem que eu fui claro o suficiente, procurem em outros lugares. Mas entender o que é uma distribuição de probabilidades é um dos assuntos mais importantes aqui, que eu gostaria que vocês saíssem. E o que ele é? Dado um certo processo aleatório, a gente vai criar uma pequena tabela contendo uma lista de eventos e a probabilidade de cada um desse evento. Então eu coloquei um índice I aqui para vocês entenderem que cada evento seria um índice desses. E vamos supor que no processo P eu tenha um evento I1, um evento 2, um evento 3 e assim por diante. Poderia ter I3, I4, vamos trabalhar só com 3.

**[01:40]** O PI, nessa tabela de distribuição de probabilidades, eu vou até trocar a cor aqui, seria a probabilidade de cada um desses eventos. Então o evento 1 poderia ser 0.25, depois a gente teria 0.5, depois eu teria mais 0. Vamos terminar aqui com 0.20. E a partir dessa tabela de distribuição de probabilidades, eu poderia vir e criar um gráfico que tem um outro conceito extremamente importante, que é o chamado histograma. O histograma nada mais é do que uma representação gráfica dessa nossa tabela de distribuição de probabilidades associada a um certo evento. Então aqui o que a gente faria? A gente colocaria cada um dos eventos, então eu teria o evento 1, aqui eu teria o evento 2 e aqui o evento 3. E aqui do lado eu teria a probabilidade desse evento I.

**[02:27]** E a gente colocaria uma... É muito comum a gente fazer histograma com gráfico de barras, onde eu teria uma barrinha para cada uma das probabilidades e estariam marcados dessa forma. Então o histograma é isso, é um gráfico que vai apresentar como está distribuída uma certa probabilidade de um evento. Ele vai ser útil para toda a teoria probabilística que a gente vai estudar depois. Conceito importante que eu já comentei, o somatório de todas as probabilidades aqui tem que dar 1, senão ele não pode ser classificado como uma distribuição de probabilidades e cada um desses eventos aqui não pode ter probabilidade negativa. Não posso ter menos 10% de um evento acontecer. Ou ela é zero ou ela vai no máximo até 1. Só que se ela for até 1, os outros têm que ser reduzidos para comportar isso aqui.

**[03:12]** Vamos dar um exemplo. Vamos supor que eu aqui moro em Porto Alegre e eu estou fazendo um experimento que eu vou sair na rua aleatoriamente e começar a perguntar para as pessoas qual o estado que elas nasceram. Vocês vão imaginar que para os estados de vocês isso poderia ser traduzido matematicamente como um processo aleatório, onde o evento seria a resposta da pessoa e o processo seria eu ir para cada uma dessas pessoas e perguntar para elas qual é o estado que elas nasceram. Então, o que eu espero desse resultado? Aqui eu teria o evento e aqui a probabilidade de cada um desses eventos. O que eu espero? Que a grande maioria das pessoas que eu entreviste aqui em Porto Alegre sejam do estado do Rio Grande do Sul. Talvez a gente tenha algumas pessoas de São Paulo, algumas pessoas do Rio de Janeiro, algumas pessoas de Santa Catarina.

**[03:58]** É esperado que eu tenha alguma coisa em torno de 90%? Aqui talvez em São Paulo alguma coisa em torno de 3%? Rio de Janeiro alguma coisa em torno de 2%? Santa Catarina em torno de, sei lá, 1%? Talvez Santa Catarina até seja mais, mas só para fim didático aqui. E aqui vão ter todos os outros estados, talvez pessoas de outros locais. Eu poderia repetir esse evento aqui muitas vezes, mas isso aqui seria uma curva de distribuição de probabilidade que a gente já acabou de comentar. E eu representaria isso aqui colocando Rio Grande do Sul, São Paulo, Rio de Janeiro, Santa Catarina. E eu teria uma probabilidade dessa vez, se vocês compararem, desculpa, aqui em São Paulo seria muito menor, Rio de Janeiro muito menor, Santa Catarina muito menor. Vocês conseguem reparar que aqui a gente tem uma certa forma diferente.

**[04:47]** E as formas que o nosso histograma vai assumir vão ser muito importantes para o nosso estudo quando a gente tentar modelar matematicamente essas distribuições em uma função. Isso vai ser um assunto para daqui a pouquinho, mas, em essência, uma distribuição de probabilidade é isso. E a gente pode ter distribuições de probabilidade de dois tipos. Probabilidades, distribuições discretas, ou seja, a gente tem um número finito de eventos aqui, e eu poderia ter, e a grande maioria dos eventos da natureza e as coisas que a gente vai metrificar no mundo real, elas são do tipo contínua. O que seria uma distribuição do tipo contínua? Vamos supor que no meu estudo, em vez de eu perguntar o estado da pessoa, eu pergunte para ela qual a altura dessa pessoa.

**[05:36]** Então eu teria que o meu evento aqui seria a altura de cada uma das pessoas e a probabilidade de cada um deles seria um valorzinho aqui. E eu poderia ter lá 1,60, 1,61, 1,62. Só que se a gente fosse medir as pessoas com um paquímetro para ter uma precisão milimétrica, se eu fosse megalomaníaco e quisesse fazer um estudo superdetalhado, eu poderia não só me limitar a medir 1,61 ou 1,62, eu poderia vir aqui e medir 1,601 ou poder colocar uma quarta casa decimal aqui, 1,6012. Então vocês reparam que a quantidade de eventos que eu teria aqui iria para perto do infinito, porque eu teria muitas possíveis variações. Pensem, mesmo dentro de um metro, eu teria 10 mil variações aqui.

**[06:24]** Eu poderia ir cada vez maior. Então a gente vai chamar de uma distribuição contínua quando, na verdade, a gente não tem mais algumas poucas opções ou opções limitadas, mas a gente tem uma curva que é muito suave e ela tem infinitos pontinhos aqui embaixo com várias variações. Esse tipo de curva aqui é muito mais comum na natureza a gente estudar, mas eu quero que vocês compreendam essa diferença entre distribuições discretas e distribuições contínuas. Reparem que se a gente for analisar uma distribuição desse ponto em específico aqui, provavelmente ela vai ser muito perto de zero. Os pontos aqui, por si só, cada um individualmente vão ser muito próximos de zero, porque qual é a chance de eu encontrar uma pessoa na rua com 1,6012? Isso aqui tendem a ser mais próximos de zero, porque o somatório agora, a área sobre essa curva aqui, tem que ser igual a 1.

**[07:12]** Então é isso. Qualquer dúvida que tenha ficado em relação a esse conceito, que como eu disse, ele é muito importante, deixe nos comentários abaixo.

---

← [Lei dos grandes números](../m04-probabilidade-e-estatistica/da21-m04-a03-lei-dos-grandes-numeros.md) · [Independência de eventos e probabilidade condicional](../m04-probabilidade-e-estatistica/da21-m04-a05-independencia-de-eventos-e-probabilidade.md) →
