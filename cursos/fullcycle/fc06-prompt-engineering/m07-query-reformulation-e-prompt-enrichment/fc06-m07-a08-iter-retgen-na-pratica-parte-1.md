---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Prompt Engineering"
modulo: "Query reformulation e prompt enrichment"
aula: 8
titulo: "ITER-RETGEN na prática - parte 1"
duracao: "06:56"
status: transcrita
conteudo_id: 16752
video_id: "aeb4003c-24fb-430e-accb-4a87089f9900"
temas: []
---

# ITER-RETGEN na prática - parte 1

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Prompt Engineering](../fc06-prompt-engineering.md) › [Query reformulation e prompt enrichment](fc06-m07-query-reformulation-e-prompt-enrichment.md)

← [Resposta simples sem expansao na prtica](../m07-query-reformulation-e-prompt-enrichment/fc06-m07-a07-resposta-simples-sem-expansao-na-prtica.md) · [ITER-RETGEN na prática - parte 2](../m07-query-reformulation-e-prompt-enrichment/fc06-m07-a09-iter-retgen-na-pratica-parte-2.md) →

## Resumo da plataforma

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Agora que entendemos a ideia b&aacute;sica, pedi para ele explicar sobre LangChain e LangGraph, com uma resposta simples do GPT. O que farei agora? Vou abrir outro arquivo e tentar explicar a ideia principal dele, executando-o. Ele ficou um pouco grande, mas consegue enriquecer as coisas em um fluxo bem interessante. Achei que ficou bacana como exemplo.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Preciso da sua aten&ccedil;&atilde;o agora. Vamos nessa. Criei o chat, e voc&ecirc; perceber&aacute; que tenho alguns prompts aqui. Se voltarmos ao diagrama, esses quatro elementos v&atilde;o se comportar como quatro tipos de prompt.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Primeiro prompt (draft):</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Tenho uma vari&aacute;vel de input &quot;question&quot;. Este prompt inicial gera um rascunho. Instruo que ele &eacute; um expert assistente com conhecimento inicial limitado, e que deve responder &agrave; pergunta, mas marcando pontos e detalhes espec&iacute;ficos que estejam faltando. Uso [MISSING] como marcador para coisas como: vers&otilde;es espec&iacute;ficas, datas de lan&ccedil;amento, especifica&ccedil;&otilde;es t&eacute;cnicas, par&acirc;metros, performance, compara&ccedil;&atilde;o de dados, implementa&ccedil;&atilde;o, casos de uso reais, limita&ccedil;&otilde;es, roadmap, etc. Pe&ccedil;o para ser detalhista, mas sem gerar mais de cinco missing markers para n&atilde;o ficarmos horas iterando. A resposta gerada aqui &eacute; um draft com lacunas.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Segundo prompt (gera&ccedil;&atilde;o de perguntas): Este prompt recebe o draft com os gaps e, para cada item faltante, formata como uma pergunta. Instruo para trazer os dados mais reais poss&iacute;veis, com exemplos como &quot;for missing version numbers, LangChain at 0.1.0&quot;. O objetivo &eacute; gerar queries para obter as informa&ccedil;&otilde;es faltantes.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Terceiro prompt (fill): Recebe a quest&atilde;o original, o draft atual (que pode ser de primeira ou segunda intera&ccedil;&atilde;o) e as informa&ccedil;&otilde;es coletadas. Instruo para substituir entre um e dois missing markers com informa&ccedil;&otilde;es concretas, usando as informa&ccedil;&otilde;es fornecidas. &Eacute; importante n&atilde;o adicionar novos missing markers e substituir o texto [MISSING] por conte&uacute;do real. Dou exemplos do que fazer e do que n&atilde;o fazer. A ideia &eacute; manter o progresso conforme preenchemos as lacunas. Ao final, deve escrever toda a resposta com os missing markers substitu&iacute;dos.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Quarto prompt (expans&atilde;o): Adicionei este porque, muitas vezes, o modelo &eacute; muito inteligente. Ao fazer uma pergunta, todas as lacunas j&aacute; eram respondidas de uma vez, e quase n&atilde;o havia intera&ccedil;&atilde;o. Quando isso acontece, pe&ccedil;o para ele pegar o draft e buscar informa&ccedil;&otilde;es ainda mais espec&iacute;ficas, gerando mais partes faltantes para enriquecer o documento com mais uma rodada.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Para o v&iacute;deo n&atilde;o ficar muito longo, vou parar aqui e continuo em seguida.</span></p>

<div>&nbsp;</div>

## Transcrição

**[00:01]** Bom, pessoal, agora que a gente entendeu essa ideia básica, pedi para ele explicar sobre LengChain e LengGraph, com uma resposta simples aqui do GPT, o que eu vou fazer agora? Eu vou abrir um outro arquivo, mas eu vou tentar passar por esse arquivo explicando a ideia principal dele e executar, porque ele ficou meio grandinho, eu tenho que admitir, mas ele consegue enriquecer as coisas num fluxo bem legal. Eu achei que ele ficou bacana pra dar como exemplo aqui pra gente, tá? Então, o lance é o seguinte, tá? Então, agora que eu preciso muito da sua atenção. Vamos nessa. Então, criei o chat, mas agora você vai perceber que eu tenho alguns prompts que eu criei aqui, tá? Se a gente voltar no Scalidraw, você vai perceber que esses quatro caras aqui, eles vão basicamente se comportar como quatro tipos de prompt. Então, ele tem aqui uma variável de input question, e aqui eu tenho esse meu prompt inicial, que é o meu draft. Lembra que a gente gera um rascunho. E aqui eu estou falando que ele é um expert assistente, com conhecimento inicial limitado, para ele responder a pergunta, mas ele tem que marcar...

**[01:28]** muitos pontos e detalhes específicos que estejam faltando. Então, eu pedi use missing, três tracinhos, markers para o quê, por exemplo? Specific version, numbering, release dates, technical specification e parameters, performance, comparação de dados, implementação, casos de uso de real world, limitações, roadmap e etc. Então, nesse caso aqui, se você perceber, eu estou pedindo para que, baseado na pergunta do cara, eu vou responder Mas na hora que eu vou responder, eu vou ter que marcar coisas que podem estar faltando que eu não tenho total acesso ou que eu não sei até agora. Então é basicamente isso. Eu falei, seja thorough, ou seja, seja bem detalhista, para no que especificar que realmente entendo o que é uma resposta completa. Não gere mais de cinco missing markers. Eu coloquei isso para a gente não ficar uma hora iterando, porque esse negócio pode ficar ali um bom tempo num loop até ele pegar uma resposta gigante, tá? E daí, eu tenho question, que entra no meu template, e a answer, que ele vai responder aqui com esse draft aqui para mim.

**[02:52]** O outro cara que eu tenho aqui é um draft, mas esse draft, ele é para fazer o quê? As perguntas, tá? referentes às partes que estão missing nessa primeira resposta. Deixa eu fechar isso aqui. Então, basicamente, ele está fazendo o seguinte, olha, você recebeu o seguinte draft com os seguintes gaps e eu peguei o draft que veio do prompt de cima. Daí eu falei, para cada item que está faltando, pegue essas informações como um gap e formate elas como o nome do Missing que está faltando, o tópico, e trazer realmente real informação sobre isso. E daí eu coloco, tente trazer os dados mais reais possíveis. Daí eu dei um exemplo, for MissingVersion, numbers, LangChain, at the...

**[03:49]** 0.1.0 e trouxe aqui a informação. Aí, liste essas informações para cada gap, no máximo de cinco itens. Então, aqui, nesse momento, o que eu estou fazendo é pegando esses itens e gerando isso como uma query para a gente ter essas informações. Então, no final das contas, aqui eu estou gerando perguntas daquilo que está faltando. Aí, nesse outro prompt que eu tenho, eu tenho um fill prompt. O que ele vai fazer? Ele vai pegar a minha questão original, ele vai pegar o meu draft, tá? a iteração que eu estou ali no meu draft, porque eu posso ter primeira, segunda iteração, eu posso fazer o loop várias vezes, e aí eu coloco assim, olha só, informação para ajudar você a completar os gaps. E aqui tem a pergunta, que foi feita no prompt anterior, e a resposta.

**[04:45]** E agora, o que eu estou colocando aqui? Você tem que, pelo menos, substituir entre um e dois Missing Markers com informações concretas. Você tem que substituir o texto Missing com conteúdo real e não mantém o Marker, porque senão vai ficar escrito Missing. Use a informação acima, que foi dada no conteúdo. Não adicione nenhum Missing Marker mais, porque, às vezes, ele poderia começar a criar outro Missing. E aqui eu dei alguns exemplos. Exemplos do que fazer. a Missing está faltando a versão, mantém o Keep in the Marker. O jeito certo, o language chain, etc., substituindo o conteúdo. E daí eu falei que é importante entender a iteração, que ela vai manter o progresso conforme a gente vai filling the gaps, a gente vai resolvendo os buracos das perguntas que a gente não completou ainda. E depois, escreva toda a resposta com os missing markers replaced. Então, basicamente, agora que você conseguiu pegar tudo isso, todas as informações que você já tem, substitua esse cara e gere o texto inteiro com o que foi substituído. Então, essa que é a ideia.

**[06:00]** Um outro prompt que eu adicionei aqui, no caso, foi para expandir. Por quê? Porque, muitas vezes, o modelo é muito inteligente. Aconteceu isso várias vezes aqui. Então, eu fazia uma pergunta sobre LandGraph, sobre Go, e as perguntas... que eram geradas como missing no primeiro prompt, todas elas já eram respondidas no segundo. Então, a gente quase não tinha interação, porque o modelo era muito bom para responder todas as perguntas. Então, quando a gente, numa tacada só, consegue resolver todas, o que eu peço? Eu peço para ele pegar o draft agora e buscar a informação ainda mais específica. para ele gerar mais partes que estão missing, para ele fazer mais uma rodada e enriquecer mais o documento. Para o nosso vídeo não ficar muito grande, eu vou parar aqui e eu continuo em seguida.

---

← [Resposta simples sem expansao na prtica](../m07-query-reformulation-e-prompt-enrichment/fc06-m07-a07-resposta-simples-sem-expansao-na-prtica.md) · [ITER-RETGEN na prática - parte 2](../m07-query-reformulation-e-prompt-enrichment/fc06-m07-a09-iter-retgen-na-pratica-parte-2.md) →
