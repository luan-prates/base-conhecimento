---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Testes e Evaluation em Arquiteturas com IA"
aula: 10
titulo: "Realizando experimento no Langfuse"
duracao: "09:12"
status: transcrita
conteudo_id: 18789
video_id: "abc9c572-e8d3-4303-a44c-36b976254aa3"
temas: []
---

# Realizando experimento no Langfuse

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Testes e Evaluation em Arquiteturas com IA](fc11-m08-testes-e-evaluation-em-arquiteturas-com.md)

← [Entendendo falhas de onde e quem](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a09-entendendo-falhas-de-onde-e-quem.md) · [Avaliando resposta final](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a11-avaliando-resposta-final.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No vídeo anterior a gente começou a explorar mais esses problemas que a gente acaba tendo por componentes, e aí quando a gente identifica problemas no componente, a gente consegue saber onde a gente vai resolver esse problema. Agora, o grande ponto interessante aqui é o seguinte, eu posso, na realidade agora, fazer uma rodada completa desses meus componentes. E aí eu consigo jogar essa rodada no meu LangFuse. Então eu tenho esse comando, que é o run components eval true, e aqui eu só estou dando um eval components. E se você perceber, eu não estou com a flag menos menos no LangFuse, porque agora eu quero mandar isso aqui para o LangFuse. Então aqui nesse caso, ele vai rodar um caso, os 37 casos aqui para mim.

**[00:53]** Então o que ele está fazendo? Ele está pegando... pegando a pergunta, chamando o modelo, pegando o resultado do modelo, e daí ele está pegando essas informações e subindo para o LangFuse. E aí, no caso, o que a gente vai ter? A gente vai ter a pergunta, nós vamos ter a resposta esperada, que a gente criou no nosso dataset, por conta do dataset. E por terceiro, a gente vai ter a resposta gerada pelo modelo e a gente vai ter o score por cada uma daquelas etapas. Mas lembrando sempre que não necessariamente esse score vai mostrar onde está o problema. Ele pode mostrar... Quem teve o problema ali, na realidade, ele vai mostrar onde estava o problema ali no re-ranking, mas o problema surgiu, por exemplo, numa etapa anterior, tá?

**[01:45]** Então a gente tem que ter esse tipo de clareza, por isso que a gente teve um vídeo só para falar sobre isso. Então ele vai rodar aqui esses 37 casos, e daí com esses 37 casos a gente consegue fazer uma avaliação lado a lado, tá? Isso aqui vai demorar, eu acho que uns 5 minutos para rodar. Eu não quero esperar tanto, então o que eu vou fazer aqui vai ser o seguinte, eu vou abrir o meu LangFuse e a gente provavelmente já vai ver um experimento que ele vai trazer. Então se eu for aqui no meu LangFuse e clicar em experiments, eu vou dar um atualizar aqui. E se você olhar aqui, eu já tenho um experimento aqui que tem 16 itens por enquanto, são 37 no total. E ele fala qual foi o meu dataset aqui. Quando eu entro no meu experimento, agora que as coisas acabam ficando bem interessantes.

**[02:35]** Por quê? Olha só que interessante. Eu tenho o input, que é a questão. Quero abrir um chamado urgente. O expected output. Eu tenho as tags. Eu tenho o expected plan. O should answer false. Ou seja, isso aqui é o que eu espero como resultado. E agora eu tive esse output como resultado do modelo. Certo? Que são esses outputs. Então, baseado nesse output, eu tive aqui no final das contas o meu score aqui calculado. E nesse caso, quero abrir um chamado urgente. O clarification ficou como zero. O planner ficou com clarification matched zero aqui para mim. Deixa eu dar uma atualização, inclusive, nesses caras aqui. Fica melhor para eu ver. Zero.

**[03:25]** Agora, se a gente for olhar aqui, qual o limite do meu plano? E aí o clarification skip retrieval e o clarification match ficam como um. Por quê? A gente entra naquela pergunta clara. É uma pergunta ambígua e já que é uma pergunta ambígua, ele teve que fazer uma clarificação e ele teve que dar um skip na parte do retrieval aqui para mim. Então, porque é uma pergunta ambígua. Se eu olhar aqui esse caso, eu já tenho o quê? É uma outra pergunta, é quanto paga? Então, aqui eu tenho um e um no score. Aqui, outra pergunta ambígua do suporte do plano da empresa. E aqui a gente vai andando. Então, aqui, commercial, downgrade, próximo ciclo. Ou seja, a partir de quanto vale eu fazer o downgrade do plano?

**[04:15]** E aqui, se eu olhar o score, deu um, o planner deu um, o planner type, a Dock Coverage, ele não falou especificamente de qual plano, e aqui eu tenho o Plan Match 1, e eu tenho o Source Capt, agora 1 aqui também. Então, quando a gente começa a olhar, a gente começa a ver quais são os itens que estão passando, e quais os itens que não estão passando. E aí, quando a gente começa a ter essa informação, a gente começa a verificar se é realmente, tá? Esse componente, ele... Como se diz? esse componente em específico que eu estou verificando tem problema ou não, porque agora eu tenho um score para cada etapa, basicamente, do meu pipeline. E aí tudo começa a mudar, eu posso fazer meus filtros aqui, eu posso buscar todos os caras que têm um filtro com score igual a tanto, ou seja, eu falo assim, o clarification, o plan match com score igual a zero. Então, aqui ele vai trazer qual que é esse cara aqui para eu conseguir olhar e entender.

**[05:20]** Então, eu consigo fazer diversos filtros aqui para eu conseguir trabalhar. Agora, se você perceber, as coisas começam a ficar bem melhores, nesse caso, quando eu estou usando o LangFuse, porque eu tenho uma clareza muito melhor. E aqui eu posso, inclusive, fazer o entendimento. Por que ele deu esse problema? Então, Missing Policy, Plan DSLA e Plan, aqui para mim. E se eu clicar nesse item, eu vou para o tracing desse item. E aí no tracing eu consigo entender melhor. Demorou tanto tempo, ele chamou esses caras aqui no experiment item task. E agora aqui na parte de avaliação. O que aconteceu de cada ponto. E eu tenho de uma forma agregada vendo o que está acontecendo aqui.

**[06:07]** Nesse caso, ele acabou nem chamando todos esses itens, principalmente porque eu já tive os erros aqui nesse cara. Mas eu consigo, na realidade, ver todos os itens, tudo o que ele trouxe. Por quê? Porque aquela parte de tracing, para mim, é importante. Então, não sei se você começa a fazer sentido para você, mas... Eu não tenho agora somente o EVOL. Eu consigo sim olhar para o meu EVOL e eu consigo ver que ele tem o problema que ele pode estar causando aqui nesse momento. Mas quando eu quero ir mais a fundo ainda, eu consigo olhar até o tracing daquilo para a gente ver todas as informações que vierem em cada span. Mas lembre-se, tracing ajuda a gente a observar.

**[06:53]** Aqui a gente está, na realidade, testando... O resultado do modelo baseado em um resultado que eu estava esperando referente ao resultado que não necessariamente veio da forma como eu queria. Então, isso aqui que é uma das coisas importantes para que você consiga levar em consideração. Então, quando eu estou fazendo esses tipos de EVOL, eles vão realmente me ajudar a trabalhar e ter essas informações lado a lado para me ajudar. a conseguir entender o que está acontecendo com cada item. E isso, quando eu tenho dentro de uma ferramenta, acaba ficando bem melhor. Porque se você perceber, eu tenho essas informações também no meu terminal, quando a gente olhou.

**[07:39]** Porém, aqui o que acontece? Eu tenho experimentos, certo? E eu consigo começar a comparar diversos experimentos. Então, lembra que eu falei de baseline? Ou seja, esse cara aqui é a minha baseline desse experimento. Mas, de repente, eu faço alterações e agora eu começo a comparar também o meu outro experimento baseado na baseline que eu tinha, para ver se eu melhorei ou piorei referente ao experimento anterior. E aí as coisas começam a ficar mais interessantes para a gente. Fechou? Então, eu queria ter dado, na realidade, essa visão... aqui para vocês, para vocês entenderem o quão importante é você ter um dataset bem feito e como que você consegue pegar problemas e falhas para a gente ir arrumando e daí a gente falar, cara, esse dataset que eu estava esperando agora está ok de acordo com as respostas do modelo. Opa, e se eu trocar o modelo? Será que essas minhas respostas mudam?

**[08:37]** Então, isso aí são pontos importantes e sem isso... realmente fica difícil de a gente conseguir testar problemas de regressão. Porque o que acontece? Às vezes a gente está achando que o nosso reg não está legal e daí o que começa a acontecer? A gente começa a mexer em tudo quanto é lugar. Mas a gente pode ter regressão em outros. Então, quando você tem um dataset e a gente joga sempre essas comparações, a gente consegue ver se a gente teve problemas de regressão e coisas que a gente vai vendo ao longo do tempo. Fechou? Então, é isso aí, galera.

---

← [Entendendo falhas de onde e quem](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a09-entendendo-falhas-de-onde-e-quem.md) · [Avaliando resposta final](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a11-avaliando-resposta-final.md) →
