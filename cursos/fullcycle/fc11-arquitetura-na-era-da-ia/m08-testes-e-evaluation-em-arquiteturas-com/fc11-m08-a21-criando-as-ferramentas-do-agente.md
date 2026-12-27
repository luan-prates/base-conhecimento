---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Testes e Evaluation em Arquiteturas com IA"
aula: 21
titulo: "Criando as ferramentas do agente"
duracao: "07:10"
status: transcrita
conteudo_id: 18800
video_id: "ad0c2639-7071-45ae-8e51-a85c85cccf24"
temas: []
---

# Criando as ferramentas do agente

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Testes e Evaluation em Arquiteturas com IA](fc11-m08-testes-e-evaluation-em-arquiteturas-com.md)

← [O mini-projeto Support Triage Agent](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a20-o-mini-projeto-support-triage-agent.md) · [Criando o agente simples de triagem](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a22-criando-o-agente-simples-de-triagem.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora, para que a gente comece a mexer com esse agente que a gente vai criar, a primeira coisa que eu quis fazer aqui é trabalhar com as ferramentas. Então, se você olhar, eu vou ter aqui três itens importantes para a gente verificar. Um item é o Get Current Usage, o outro é o Create Support Ticket e o outro é o Search Knowledge Base, aqui para a gente. O que que acontece? Se você olhar aqui o meu programa, tá? Você vai ver que eu tenho um get pipeline somente para eu acessar a pipeline do RAG, mas olha aqui, aqui a gente já começa com a minha anotação aqui, arroba tool, que vai ser utilizado ali pelo meu agente, tá? Uma coisa importante que quando eu tenho essa tool aqui e o meu agente for olhar...

**[00:48]** ele vai olhar essa docstring e essa docstring vai mostrar para ele se vale a pena ele chamar essa ferramenta ou não. Ou seja, o que está escrito aqui é muito importante, porque o agente vai se basear nisso para fazer a chamada de ferramenta. Então aqui, quando ele dá um Search Knowledge Base, basicamente ele está chamando o pipeline, pegando a questão... usando o re-rank e fazendo o debug igual a falso. Ou seja, no final das contas, eu estou pegando os dados do pipeline, pegando os resultados das sources e tudo mais, e eu vou responder esse cara aqui para ele com a resposta. Basicamente é isso que eu faço. Eu tenho uma outra tool, que é o Get Current Usage, e basicamente é para ele pegar, aqui no nosso caso, um dado fake, que está na minha pasta data, que ele vai olhar e vai mostrar...

**[01:38]** Por tenant, quanto que foi a utilização ali para a gente. Ou seja, é um dado falso, eu não ia criar um banco de dados para ter um número. Então eu criei isso aqui no JSON. E o outro cara é o createSupportTicket. O Create Support Ticket, também para não ter banco de dados, cada vez que a gente cria, ele cria um novo artefato ali. Então, um novo JSON, onde cada um vai ter, no final das contas, o ticket de suporte. Perceba que ele recebe como parâmetro a severidade P1, P2, P3, ou seja, se eu mandar um parâmetro inválido aqui, P4, provavelmente ele vai dar erro. Mas uma coisa interessante é que, mesmo que ele dê erro, ele sempre vai ter que retornar o resultado. E esse resultado vai ter que ser legível. Por quê?

**[02:26]** Porque o agente vai pegar essa ferramenta e vai te consultar. Se retornar um erro estourando para o agente, vai dar ruim. Então, a ferramenta sempre tem que retornar de uma forma legível para o agente para ele entender o que está acontecendo, mesmo que tenha sido acontecendo um erro ali. Então, eu tenho aqui a minha lista de support tools que eu vou passar para o meu agente. Eu tenho um método aqui chamado show, vocês já vão ver. E aqui eu tenho o meu main. Então, o que esse meu main aqui faz? Eu tenho um show onde eu vou passar o meu cara 1, onde eu vou chamar a ferramenta get current usage e aqui eu Vou mostrar quando ele tem um tenant que existe e outro tenant aqui, ou seja, Basicamente, ele vai usar as informações que ele tem para pegar a current usage que está dentro da nossa pasta data aqui para a gente, currentusage.json. Então é esse cara aqui.

**[03:20]** Perceba que eu só tenho um tenant, eu tenho o FCIA, Não tenho aquele Acme ali para a gente. Então, Esse aí é um ponto importante. Vamos voltar aqui para o Support Tools. Eu tenho o item 2, que é o Create Support Ticket. Ou seja, eu estou passando o parâmetro aqui, Valid, e aqui o Create Support Ticket, aqui, Invoke, aqui para a gente. E aí, eu tenho também a opção que é para ele dar um invoke com a severidade 2. Então, vamos ver como é que esse cara fica. E aí, eu tenho um parâmetro chamado Reg Tool, que eu posso passar, ou seja, menos --mag, menos --include rag tool, que nesse caso ele vai fazer uma chamada do pipeline. Então, nesse caso, ele vai chamar o modelo, vai ter custo, que acaba entrando nessa minha última questão aqui em relação a isso, tá? Então, para a gente ver esse cara rodando, no final das contas, acaba sendo, de forma geral, simples, né? Porque eu tenho que simplesmente rodar o meu Python --F, aqui para mim, e depois que eu fizer isso, eu posso utilizar o AddIncludeRegTool aqui também.

**[04:34]** Então, vamos lá aqui. Aqui eu tenho, aqui é das aulas anteriores, então eu tenho um Python -M, a AppSupportTools aqui para a gente. E olha só que interessante aqui, o GetCurrentUsage, non-tenant, e eu trouxe aqui o resultado como JSON com resultado. E aqui a non-tenant, Error, a non-tenant Acme. Então, você percebe que o agente iria receber a informação desse jeito, e é isso que é importante. Create support ticket, o dado do ticket, severidade P2, status created, e quando está o empty, o summary aqui, erro, o summary tem que, não pode estar em branco, né? Então, eu tenho duas opções, sempre uma que funciona, outra não. Uma válida e outra com o empty summary aqui, onde eu deixei esse cara em branco, né? E o terceiro foi skipped, né?

**[05:23]** Ele foi skipped por conta que esse cara não foi passado aquela --menos --, né? Ali na nossa frente. Então, isso aí é um ponto importante aqui pra gente se ligar. Uma outra coisa interessante, quer ver? Onde eu tenho supportetickets.json. Ó, cada chamada que eu for fazendo, ó. Ele vai trazendo aqui os tickets de suporte que ele vai gerando, simulando ali, obviamente, um banco de dados. Então, é somente para constar esse cara aqui. Agora, a gente tem aquele outro caso onde eu posso adicionar nessa rodada o meu --menos --include, como é que é o parâmetro aqui? Deixa eu abrir aqui.

**[06:09]** Meu SupportTools. Aqui, --menos --include rag tool. Então, eu vou rodar esse cara. --menos --include reg2. Quando ele vai rodar o terceiro, o que ele vai fazer? Ele vai rodar o nosso reg e vai pegar a resposta. Então, ele usou a ferramenta 3. qual é o prazo de resposta enterprise e a answer foi o prazo de resposta para um chamado até uma hora com atendimento 24 por 7, o sources e ele trouxe a fonte aqui para a gente. Então perceba que cada ferramenta tem um objetivo diferente. Uma consulta, uma cria alguma coisa e outra faz uma consulta semântica, né? A outra consulta é como se fosse uma chamada...

**[06:55]** De API, um dado ativo e não algo documental no final das contas. Então, essa é a ideia. Falamos apenas de ferramentas. A gente não criou nenhum agente por enquanto. Então, vamos nessa.

---

← [O mini-projeto Support Triage Agent](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a20-o-mini-projeto-support-triage-agent.md) · [Criando o agente simples de triagem](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a22-criando-o-agente-simples-de-triagem.md) →
