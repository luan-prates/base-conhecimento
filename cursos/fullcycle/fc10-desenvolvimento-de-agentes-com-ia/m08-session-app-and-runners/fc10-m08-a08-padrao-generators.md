---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Session app and runners"
aula: 8
titulo: "Padrão generators"
duracao: "09:55"
status: transcrita
conteudo_id: 18483
video_id: "d2ef8da3-ac4b-4fa1-b528-59e6af01d428"
temas: []
---

# Padrão generators

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Session app and runners](fc10-m08-session-app-and-runners.md)

← [Primeiro exemplo de conversação usando a WEB](../m08-session-app-and-runners/fc10-m08-a07-primeiro-exemplo-de-conversacao-usando-a-web.md) · [Padrão async e event loop](../m08-session-app-and-runners/fc10-m08-a09-padrao-async-e-event-loop.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos falar sobre o padrão generators, que é o padrão crucial que permite que nós tenhamos esse formato de execução do ADK. Veja que essa linha do runner run async não significa que nós temos um array para cada evento que está acontecendo, nós estamos capturando. Não, nós temos uma estrutura de repetição que captura esse evento, mas esses eventos vão sendo produzidos de forma dinâmica. Porque acontece HTTP, principalmente, porque tem a chamada para LLM, mas pode ter banco de dados, pode ter N coisas que nós não temos certeza quando vão acontecer. Então, esse evento que está aqui, ele é recebido à medida que ele vai acontecendo.

**[00:55]** Então, nós temos uma função que, na verdade, não devolve apenas um valor como retorno, mas devolve vários valores. E o for ajuda com que a gente vá capturando esses eventos conforme eles vão acontecendo. Então, a base disso, na verdade, uma das bases, porque nós temos o padrão assíncrono que eu não vou falar nessa aula, é o padrão generators, que existe no Python, existe no JavaScript, em várias outras linguagens. Você precisa entender como funciona esse padrão, porque, de alguma forma, ele vai estar no seu projeto, ou no seu framework, ou na sua biblioteca. Nós podemos ter uma função que processa algo, que normalmente vai ter um return, com um valor, ou se eu quero retornar vários valores, gera um array, uma lista, no caso do Python.

**[01:53]** Mas o problema é que, para o caso do ADK, eu tenho eventos dinâmicos. Então, a função vai ter que ficar retornando as coisas conforme elas acontecem. É como se fosse um stream, ela vai colocando os pedacinhos. Com uma função convencional, eu não consigo fazer isso. E o generator me permite fazer esses retornos dinâmicos. Então, vamos idealizar que eu vou processar algo e eu retorno um primeiro resultado. Depois eu processo algo novamente e retorno outro resultado. Este yield... ativa o padrão Generators. Ele equivale ao retorno, porém ele faz muito mais do que isso. Veja só, se eu colocar aqui resultado é igual a processar algo, ao ativar um atalho aqui do VSCode, ele me mostra a tipagem.

**[03:01]** Então, quando eu executo essa função, ela não retorna nem um nem dois, ela retorna um objeto que é desse tipo de Generator aqui. Aqui, ao clicar, nós temos um pouco do código - fonte dele, enfim, você pode dar uma olhada nisso. Vamos fazer um print do resultado. Então, aqui, eu vou executar esse generator.py. Então, veja que não retornou nada. Não tem o 1 nem o 2, eu tenho apenas o objeto. Nada na minha função aconteceu. Vamos colocar alguns prints, espalhados pelo código, para que nós vejamos como vai ser esse processo. Poxa, então se eu não consigo pegar o resultado, como que eu executo essa função?

**[04:06]** Nós chamamos o nextResultado, que vai executar o próximo retorno, ou seja, o próximo yield. Então aqui podemos passar o print, veja só. Então temos a linha 2 executada. E a linha 4 que retornou 1. Mas o processamento parou aqui. Então é como se nós pudéssemos controlar a execução da função. Para que eu veja o próximo resultado, eu tenho que fazer o outro next. Veja só. Ele parou aqui e não mostrou o finalizando o processo. Se eu fizer mais um, ele vai encaixar o finalizando o processo.

**[05:03]** Então, esse primeiro foi a linha 13 somente. Continuando o processo 2, foi a linha 14. E finalizando o processo mais esse erro que aconteceu, foi o próximo next. Por quê? Eu não tinha mais nenhum yield depois, então ele tenta puxar até o próximo yield. Como não tem, eu não tenho mais nada a iterar nessa função, ele vai lançar esse erro de StopIteration que serve até o ponto de parada. Nós sabemos que aqui não tem mais nada a ser retornado. Então, a função é executada aos poucos.

**[05:51]** Aqui nós estamos com dois retornos, dois yields, mas eu poderia ter aqui um for ou um while True se eu não tivesse um número de eventos a serem executados. Soubesse quantos, poderia ter aqui um código que ia gerar um yield dinâmico, retornar alguma coisa. Então isso aqui é legal para muitas situações, quando você tem uma gama muito grande de dados, imagina se você está produzindo um CSV, você pode ir fazendo a leitura desse arquivo grandão, enorme, pouco a pouco. Você não precisa carregar tudo para a memória.

**[06:38]** Isso acontece também com leitura em banco de dados. Quando utilizamos o padrão coroutine, você vai lendo a linha pouco a pouco de uma tabela monstruosa. Então, isso permite que a função vá retornando algo, mas o Python permite que a gente faça um for valor em processar algo, o próprio resultado. Na verdade, aqui nem seria necessário colocar nenhum print. Está bom. Foi feito.

**[07:26]** Então, ao executar novamente, nós vamos ver o comportamento. Na verdade aqui sem esse etc. Então pronto, finalizando o processo. Então veja que ele tentou, depois do segundo retorno, ele tentou ver se tinha mais alguma coisa. Então o que está aqui depois desse último yield também é executado. Ele vai lançar um erro, mas esse erro vai ser omitido para a gente. Então, nós estamos streamando os resultados. É o que está acontecendo aqui por detrás, mas a diferença é que, como nós temos ainda o padrão assíncrono, Nós estamos fazendo as execuções de I.O. usando o event loop, que nós vamos ver depois.

**[08:15]** Mas isso é muito legal para todas essas situações, porque, veja, no momento que eu estou executando os agentes, eu poderia querer apenas o evento final, Muitas situações, sim, né? Ah, não, para mim, se tiver 10 eventos acontecendo, eu não me importo, eu só quero o evento que é o que o agente retornou. Ok, mas você já usou muitas vezes o ChatGPT, Cloud AI, qualquer coisa de IA ali no browser, e você vê que o resultado, ele não vem de uma vez, ele vai vindo usando o streamer, vai vindo aos pouquinhos. Então isso aqui é interessante porque eu posso pegar, posso falar para ele não me retornar toda a resposta de uma vez, que ele vai me retornando os pedacinhos. Desses pedacinhos, nós vamos retornando respostas HTTP.

**[09:17]** Então esse padrão Generator me permite ter mais controle, mais visibilidade nessa gama de retornos, nessa gama de eventos que estão acontecendo. Então lembrando que esse padrão funciona... aqui no Python, no JavaScript, em várias outras linguagens. As principais linguagens sempre vão ter esse generator de alguma forma e talvez ele esteja embutido em alguma biblioteca que você não está nem percebendo. E muitas vezes ele serve para a gente poder criar essas soluções em que nós temos uma gama de coisas acontecendo e eu quero processar pouco a pouco.

---

← [Primeiro exemplo de conversação usando a WEB](../m08-session-app-and-runners/fc10-m08-a07-primeiro-exemplo-de-conversacao-usando-a-web.md) · [Padrão async e event loop](../m08-session-app-and-runners/fc10-m08-a09-padrao-async-e-event-loop.md) →
