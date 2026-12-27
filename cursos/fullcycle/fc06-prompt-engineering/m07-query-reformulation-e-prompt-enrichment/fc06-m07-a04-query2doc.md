---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Prompt Engineering"
modulo: "Query reformulation e prompt enrichment"
aula: 4
titulo: "Query2Doc"
duracao: "06:34"
status: transcrita
conteudo_id: 16748
video_id: "3f3fdb94-6d87-47c2-b93a-25651c9e5518"
temas: []
---

# Query2Doc

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Prompt Engineering](../fc06-prompt-engineering.md) › [Query reformulation e prompt enrichment](fc06-m07-query-reformulation-e-prompt-enrichment.md)

← [Fluxo basico e considerações importantes](../m07-query-reformulation-e-prompt-enrichment/fc06-m07-a03-fluxo-basico-e-consideracoes-importantes.md) · [Hyde vs Query2Doc](../m07-query-reformulation-e-prompt-enrichment/fc06-m07-a05-hyde-vs-query2doc.md) →

## Resumo da plataforma

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Agora que entendemos um pouco desse fluxo b&aacute;sico, quero trazer algumas t&eacute;cnicas utilizadas nesse processo. Essas t&eacute;cnicas normalmente possuem um contexto muito importante quando falamos de obten&ccedil;&atilde;o de dados externos, acesso a banco de dados e coisas desse tipo.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Vamos come&ccedil;ar com a primeira t&eacute;cnica, chamada Query-to-Doc. A ideia desse Query-to-Doc &eacute; bastante interessante. Quando recebemos uma instru&ccedil;&atilde;o do usu&aacute;rio, pedimos para que seja gerado algo como um documento que explique melhor o que aquela consulta realmente quer dizer.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Ou seja, ser&aacute; gerado um texto para expandir a query antes de executarmos a busca. &Eacute; como se o usu&aacute;rio fizesse uma pergunta e, antes de utiliz&aacute;-la diretamente, ped&iacute;ssemos algo como: gere um pequeno artigo sobre esse tema considerando a pergunta do usu&aacute;rio. Esse &eacute; apenas um exemplo simples.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Quando voc&ecirc; recebe esse texto gerado, percebe que passa a ter mais informa&ccedil;&otilde;es sobre aquele assunto. Isso faz com que, no momento em que realizamos a busca sobre aqueles termos, possamos receber dados muito mais precisos.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Digo isso porque o Query-to-Doc tem uma rela&ccedil;&atilde;o muito forte com um tipo de busca chamado busca l&eacute;xica. Normalmente temos fun&ccedil;&otilde;es ou algoritmos como o BM25, ou mecanismos utilizados por ferramentas como Elastic e Apache Lucene.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Esses mecanismos funcionam, basicamente, realizando um ranqueamento de palavras-chave e termos que mais aparecem para encontrar documentos relacionados &agrave;quela consulta. Ent&atilde;o, quando recebemos a instru&ccedil;&atilde;o do usu&aacute;rio, podemos pedir a gera&ccedil;&atilde;o de alguns exemplos.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Tamb&eacute;m podemos trabalhar com Few-Shot Prompting, onde fornecemos exemplos de perguntas e demonstramos como gerar um mini-documento objetivo sobre aquele tema. Depois que temos a resposta do LLM, o que fazemos &eacute; concatenar esse conte&uacute;do com a pergunta do usu&aacute;rio.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Podemos estruturar algo mais ou menos dessa forma: question, onde colocamos a pergunta do usu&aacute;rio. Em seguida, adicionamos informa&ccedil;&otilde;es adicionais geradas pelo modelo. Quando enviamos isso para realizar uma busca em um Elastic, por exemplo, o mecanismo n&atilde;o utiliza apenas a pergunta original.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Ele tamb&eacute;m passa a considerar todas as outras palavras presentes nesse mini-documento gerado, o que aumenta o contexto da busca e melhora as chances de encontrar resultados mais relevantes. Obviamente, &eacute; necess&aacute;rio ajustar bem o prompt utilizado para gerar esse documento.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Al&eacute;m disso, &eacute; importante que o texto gerado seja o mais neutro poss&iacute;vel, pois ele n&atilde;o representa a resposta final. O objetivo &eacute; apenas trazer informa&ccedil;&otilde;es relevantes que facilitem o processo de busca.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Ent&atilde;o, inicialmente, o Query-to-Doc tem a ideia de gerar textos neutros que ampliem o contexto da consulta para facilitar uma busca l&eacute;xica. N&atilde;o estamos falando ainda de busca sem&acirc;ntica baseada em vetores.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Mais adiante falaremos sobre busca vetorial. Existem outras t&eacute;cnicas que s&atilde;o mais direcionadas a esse tipo de abordagem, embora tenham algumas semelhan&ccedil;as.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">A grande ideia aqui &eacute; ter uma estrat&eacute;gia para fazer com que a pergunta do usu&aacute;rio ou as informa&ccedil;&otilde;es necess&aacute;rias possuam mais contextualiza&ccedil;&atilde;o durante o processo de busca. Esse &eacute; o ponto principal.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Outro ponto importante &eacute; entender que, nesse cen&aacute;rio, o modelo n&atilde;o &eacute; o respons&aacute;vel direto pela resposta final. Na realidade, o modelo &eacute; utilizado apenas para gerar esse mini-documento.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">O resultado final desse processo ser&aacute; a recupera&ccedil;&atilde;o de diversos trechos de documentos. Imagine que voc&ecirc; est&aacute; consultando um banco de dados e recebe v&aacute;rios trechos desses documentos, cada vez mais relevantes para aquela pergunta.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Quando chega o momento de gerar a resposta final, teremos primeiro a pergunta original do usu&aacute;rio. Em seguida, teremos algo chamado context.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Nesse contexto, inclu&iacute;mos os trechos de documentos que foram encontrados no banco de dados com base naquela busca enriquecida. A partir disso, podemos pedir para a IA responder &agrave; pergunta.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Ela ir&aacute; analisar o contexto fornecido e gerar a resposta baseada nessas informa&ccedil;&otilde;es. Ou seja, tudo isso &eacute; uma forma de manipular e estruturar melhor o prompt.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Esse processo &eacute; muito parecido com t&eacute;cnicas de RAG, que funcionam exatamente dessa maneira. A grande diferen&ccedil;a &eacute; que a principal fun&ccedil;&atilde;o da IA aqui n&atilde;o &eacute; gerar a resposta final.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">A principal fun&ccedil;&atilde;o &eacute; gerar conte&uacute;do adicional que melhore o processo de busca, permitindo recuperar documentos mais relevantes e, somente depois, produzir a resposta final. Ent&atilde;o vamos continuar, porque ainda temos mais uma t&eacute;cnica para analisar.</span></p>

<p>&nbsp;</p>

## Transcrição

**[00:01]** Bom, pessoal, e agora que a gente entendeu um pouco esse fluxo básico, eu quero trazer aqui para vocês algumas técnicas que são utilizadas, mas essas principais técnicas normalmente têm um contexto extremamente importante no que tange a pegar dados de externos, acesso a banco de dados e coisas desse tipo. Então, seguinte, vamos falar do primeiro cara aqui, que é o famoso Query-to-Doc. Então, basicamente, a ideia desse Query-to-Doc é bem interessante. Então, quando a gente recebe uma instrução do usuário, a gente pede para ter a geração num tipo de um documento.

**[00:48]** que vai explicar o que a consulta realmente quer. Ou seja, eu vou ter o texto gerado para expandir a query antes de executar. Então, é como se eu fosse fazer uma pergunta... o usuário fez a pergunta e eu peço o seguinte, gere um artigo, estou dando um exemplo simples, eu tenho um prompt aqui que eu vou te mostrar, sobre esse tema e coloca a pergunta do usuário. Na hora que você recebe esse texto, você vai perceber que você tem mais informação sobre aquele assunto. E o que isso faz com a gente? Faz com que na hora que a gente vai fazer uma busca sobre aqueles termos, eu consiga receber dados muito mais acurados. E por que eu estou dizendo isso? Porque esse Query-to-Doc tem um apontamento muito grande para um tipo de busca, que é o que a gente chama de busca léxica. Normalmente, a gente tem funções, algoritmos, como o BM25, depois você pode pesquisar, ou até mesmo a forma como o Elastic e o Apache Lucid funcionam.

**[02:01]** Mas, basicamente, na hora que você faz uma busca, ele começa a fazer um ranqueamento de palavras-chaves e termos que mais repetem para trazer documentos referentes a isso. Então, o que acontece? Quando a gente recebe a instrução do usuário, a gente vai fazer o quê? pedir alguns exemplos, e a gente pode até dar alguns exemplos, trabalhar com o Prompt Fill Shot, onde você dá exemplos de perguntas de como fazer um mini-documento bem objetivo sobre aquele tema. E aí, quando eu tenho essa resposta do LLM, o que eu vou fazer? Eu vou concatenar a pergunta do usuário, então eu posso colocar mais ou menos dessa forma aqui. Eu posso colocar assim, question, Aqui é a pergunta do usuário. Em seguida, eu posso colocar informações adicionais.

**[03:07]** E aí, o que acontece? Quando eu mando isso pra fazer uma busca num Elastic, por exemplo, o que vai acontecer? Ele vai pegar, obviamente, a pergunta, mas ele vai trazer ainda, ele vai buscar ainda por mais palavras lá no Elastic pra dar mais contexto pra gente ter mais chance de pegar esse tipo de resultado. Obviamente, né, e você tem que ajustar bem o prompt para ver como que você vai gerar esse documento, e, inclusive, fazer com que as respostas e esse prompt trabalhem de uma forma mais neutra possível, porque ele não é como se fosse a resposta final, mas é simplesmente trazer informações relevantes para facilitar esse processo de busca, tá? Então, isso aqui que é importante que você consiga entender, tá? Então, inicialmente, o Query2Doc tem a ideia de fazer um prompt para trazer textos cada vez mais neutros para eu fazer uma busca léxica e...

**[04:11]** não é uma busca semântica, ou seja, busca em vetores, a gente já vai falar sobre isso, mas também você pode fazer busca vetorial, de forma geral. Mas aí a gente já tem um outro tipo de técnica que acaba sendo mais intencional nesse tipo de coisa, mas são bem parecidos. Então, a grande sacada aqui é você ter uma estratégia e técnica para fazer com que a sua pergunta ou as informações que você precisa, elas tenham mais contextualização na busca. E aqui que é o ponto importante que eu estou querendo dizer, o seu modelo aqui, no final das contas, ele não é o maestro. Na realidade, o modelo, nesse ponto que a gente vai utilizar, ele vai gerar esse mini documento, E o resultado disso vai ser, no final das contas, diversos trechos de documentos. Imagina que você está consultando um banco de dados e vai receber um monte de trechos desses documentos, cada vez mais apurados, para na hora que você gera a resposta final, basicamente, você vai ter para a resposta final a pergunta que o cara colocou, a instrução. Aí o que eu vou pegar? Eu vou pegar algo chamado context.

**[05:31]** E, nesse contexto aqui, eu vou pegar, no final das contas, os trechos dos documentos que foram encontrados no banco de dados, baseado naquele mini-documento de na pergunta. Então, quando eu tenho isso, eu posso pedir aqui pra IA. Responda a pergunta e ela vai olhar o contexto e ela vai responder essa pergunta baseado nesse contexto ou na resposta ou qualquer coisa desse tipo. Então, é tudo uma forma de você conseguir manipular o prompt. Isso é muito parecido com técnicas de reg, que acabam fazendo exatamente isso, mas a grande sacada não está na ia gerar resposta final.

**[06:19]** Aqui, a grande sacada é a IA conseguir gerar mais conteúdo para fazer a busca, para trazer o resultado, para, sim, trazer a resposta final. Beleza? Então, vamos nessa porque a gente tem mais um cara para a gente ver aí.

---

← [Fluxo basico e considerações importantes](../m07-query-reformulation-e-prompt-enrichment/fc06-m07-a03-fluxo-basico-e-consideracoes-importantes.md) · [Hyde vs Query2Doc](../m07-query-reformulation-e-prompt-enrichment/fc06-m07-a05-hyde-vs-query2doc.md) →
