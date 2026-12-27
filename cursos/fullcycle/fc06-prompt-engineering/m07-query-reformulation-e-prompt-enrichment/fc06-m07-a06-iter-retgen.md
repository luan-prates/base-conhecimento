---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Prompt Engineering"
modulo: "Query reformulation e prompt enrichment"
aula: 6
titulo: "ITER-RETGEN"
duracao: "05:49"
status: transcrita
conteudo_id: 16750
video_id: "16124412-c0b4-4b21-957d-b92dfcaac5d1"
temas: []
---

# ITER-RETGEN

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Prompt Engineering](../fc06-prompt-engineering.md) › [Query reformulation e prompt enrichment](fc06-m07-query-reformulation-e-prompt-enrichment.md)

← [Hyde vs Query2Doc](../m07-query-reformulation-e-prompt-enrichment/fc06-m07-a05-hyde-vs-query2doc.md) · [Resposta simples sem expansao na prtica](../m07-query-reformulation-e-prompt-enrichment/fc06-m07-a07-resposta-simples-sem-expansao-na-prtica.md) →

## Resumo da plataforma

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Antes de partirmos para a pr&aacute;tica e eu mostrar alguns exemplos interessantes, quero falar sobre uma t&eacute;cnica chamada Iter-RetGen. Basicamente, esta &eacute; uma t&eacute;cnica extremamente interessante que voc&ecirc; pode usar para expandir o contexto da pergunta do usu&aacute;rio. &Eacute; uma t&eacute;cnica bem utilizada, e vou mostrar isso na pr&aacute;tica. Acredito que vale a pena entender este tipo de exemplo.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">A ideia &eacute; ter um loop iterativo que alterna entre gera&ccedil;&atilde;o e recupera&ccedil;&atilde;o. Ou seja, eu gero um rascunho e, depois, uso esse rascunho para buscar, de forma mais espec&iacute;fica, as informa&ccedil;&otilde;es que v&atilde;o me ajudar.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">O passo a passo funciona assim:</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Primeiramente, eu gero um rascunho com Missing Markers. Missing Markers s&atilde;o como lacunas dentro do texto. Vamos imaginar que eu vou fazer uma pergunta sobre a linguagem Python. Eu posso colocar: &quot;A &uacute;ltima vers&atilde;o da linguagem Python &eacute; [MISSING]&quot;. Em vez de colocar a vers&atilde;o, coloco um marcador indicando que est&aacute; faltando. Depois, posso colocar: &quot;Python foi criado por [MISSING]&quot;.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Quando eu gero esse documento com partes faltando, posso avan&ccedil;ar para a pr&oacute;xima etapa: gerar perguntas baseadas no contexto do que est&aacute; faltando. A partir dessas perguntas, posso buscar respostas e, com essas respostas, substituir os marcadores pelas informa&ccedil;&otilde;es corretas ou expandidas.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Sei que pode parecer confuso, mas vai fazer sentido. Basicamente, eu gero um rascunho com marcadores indicando informa&ccedil;&otilde;es faltantes. Depois, pego essas informa&ccedil;&otilde;es faltantes e as transformo em perguntas para realizar uma busca. Com a lista de perguntas, fa&ccedil;o a pesquisa e obtenho as respostas. Com essas respostas, reescrevo o rascunho inicial e verifico se ainda h&aacute; algo pendente. Se houver, repito o processo: fa&ccedil;o novas perguntas, busco respostas e, ao obt&ecirc;-las, gero a vers&atilde;o final, substituindo as partes importantes que precisavam ser expandidas.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">A ideia principal &eacute; criar um rascunho com peda&ccedil;os de informa&ccedil;&atilde;o faltando, gerar perguntas para obter essas informa&ccedil;&otilde;es e, com as respostas, substituir as lacunas. Isso &eacute; muito interessante porque, &agrave;s vezes, temos uma pergunta extremamente vaga e queremos uma resposta extremamente completa, o que &eacute; dif&iacute;cil para a IA fazer. Com este loop, a quantidade de informa&ccedil;&atilde;o relevante que voc&ecirc; pode trazer &eacute; impressionante.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Separo isso em quatro categorias: Draft, Query, Fill e Expansion. O processo funciona assim:</span></p>

<ul>
	<li dir="ltr">
	<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; font-size:13pt">Tenho o input do usu&aacute;rio, que pode ser uma pergunta aberta ou ruim.</span></p>
	</li>
	<li dir="ltr">
	<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; font-size:13pt">Pego essa pergunta e gero um draft de resposta, mas neste draft o prompt ser&aacute; provocativo, instruindo a verificar especialidades, trazer informa&ccedil;&otilde;es espec&iacute;ficas, e onde n&atilde;o houver certeza, substituir por [MISSING].</span></p>
	</li>
	<li dir="ltr">
	<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; font-size:13pt">Em seguida, tudo que est&aacute; marcado como [MISSING] &eacute; usado para gerar perguntas.</span></p>
	</li>
	<li dir="ltr">
	<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; font-size:13pt">Com as perguntas, fa&ccedil;o uma busca, obtenho as respostas e gero a resposta completa para o usu&aacute;rio final.</span></p>
	</li>
	<li dir="ltr">
	<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; font-size:13pt">Se houver pouca intera&ccedil;&atilde;o, ou seja, se apenas algumas perguntas foram geradas, posso fazer uma expans&atilde;o adicional, criando mais Missing Markers, gerando mais perguntas, obtendo mais informa&ccedil;&otilde;es e produzindo uma resposta final ainda mais completa.</span></p>
	</li>
</ul>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Essa &eacute; a ideia principal ao trabalhar com Iter-RetGen. Nos pr&oacute;ximos v&iacute;deos, veremos exemplos pr&aacute;ticos de c&oacute;digo para entender como criar esse tipo de comportamento na IA.</span></p>

<p><br />
&nbsp;</p>

## Transcrição

**[00:01]** E agora, pessoal, antes da gente ir pra prática e eu mostrar alguns exemplos interessantes pra você, eu quero falar de esse camarada que é chamado de Iter. RetGen. Basicamente, essa é uma técnica extremamente interessante e que você pode usar muito para conseguir expandir o contexto da pergunta do usuário. É uma técnica bem utilizada mesmo, e eu vou mostrar, inclusive, isso na prática para você. Eu acho que esse tipo de exemplo vale a pena você entender. Então, qual que é a ideia aqui? É a gente ter um loop iterativo que alterna entre a geração e recuperação. O que significa? Eu vou gerar um rascunho e, depois, eu uso esse rascunho para buscar, de forma mais específica, as informações que vão me ajudar. Então, como é que funciona esse passo a passo aqui?

**[00:54]** Primeiramente, eu vou gerar um rascunho com Missing Markers. O que isso significa? O que é um Missing Markers? É como se fossem lacunas dentro do meu texto. Então, vamos imaginar o seguinte. Imagina que eu vou fazer uma pergunta sobre a linguagem Python. Eu posso colocar, a última a versão da linguagem Python, e aqui, ao invés de eu colocar a versão, eu coloco aqui, Missing, por exemplo, está faltando, tá? Sendo que, daí eu coloco aqui, sendo que o Python foi criado por E aqui eu tenho Missing. E aí, o que acontece? Quando eu gero esse documento com essas partes faltando, o que eu posso fazer? Eu posso ir para uma etapa e fazer o seguinte. Gere perguntas para mim baseadas no contexto do que está faltando, ou o que está no missing. E aí eu vou ter diversas perguntas que eu vou gerar. E a ideia dessas perguntas é eu responder essas perguntas e com a resposta dessa pergunta eu trocar ou substituir esse cara aqui pela resposta correta ou que eu expandi, tá? Eu sei que pode parecer um pouco confuso, mas vai fazer sentido aqui pra você. Então, basicamente, eu vou gerar um rascunho onde vai ter, né, marcadores ali pra mim falando que eu tenho informações faltando.

**[02:39]** Aí, o que eu vou fazer? Eu vou pegar essas informações faltando e vou fazer isso como uma pergunta, para que isso vire uma busca para mim. Aí, uma vez que eu tenho essa lista dessas perguntas que estão faltando, eu vou fazer a pesquisa realmente das respostas dessas buscas. E agora que eu tenho essas respostas dessa busca, o que eu vou fazer? Eu vou reescrever a resposta do meu rascunho inicial, E vou verificar se tem mais alguma coisa pendente. Se tiver pendente, eu faço a busca de novo, tento fazer a pergunta, tento conseguir a resposta. Se eu conseguir a resposta, eu gero a minha versão final, substituindo aquelas partes que são importantes ou que eu poderia expandir ou não. Então, a ideia principal é criar um rascunho com pedaços de informação faltando, você fazer perguntas para conseguir a resposta dessas informações faltando. Quando você tem essas respostas, você pega aquele rascunho e substitui aquelas partes faltando pelas respostas que você conseguiu. Então, isso aí é muito interessante porque, às vezes, a gente tem uma pergunta extremamente vaga e a gente quer uma resposta extremamente completa.

**[04:00]** E isso é muito difícil para IA fazer. Com esse loop aqui, é impressionante a quantidade de informação relevante que você pode trazer em relação a isso. Então, basicamente, eu separo isso por quatro partes, quatro categorias. Um é chamado de Draft, outro Query, outro Fill e outro Expansion. Então, a ideia é a seguinte. Eu tenho aqui o input do usuário, onde ele faz uma pergunta aberta, ou uma pergunta ruim. E o que eu faço aqui? Eu pego essa pergunta e gero um draft de uma resposta, mas nesse draft, o meu prompt vai ser provocativo. E essa provocação vai ser, verifique se isso tem alguma especialidade, traga isso, traga aquilo e etc. E o que você não tiver certeza, substitua por missing. Basicamente isso.

**[04:57]** E aí, o que ele faz? Ele pega tudo que está com Missing e gera perguntas disso aí. E agora que eu tenho as perguntas, eu faço uma busca, pego as respostas e gero a resposta completa para o usuário final. Se você quiser, eu fiz isso, caso eu tenha pouca interação, ou seja, ele gerou apenas duas perguntinhas, uma perguntinha faltante ali, eu posso fazer mais uma expansão ainda, para que ele tenha mais Missing Markers, para ele fazer mais perguntas, para ter mais informação, para gerar a resposta final ainda mais completa. Então, essa que é a ideia principal quando a gente está trabalhando com esse camarada aqui. Então, nos próximos vídeos, a gente vai ver um pouco mais de código para você entender como que a gente consegue criar esse tipo de comportamento na IA.

---

← [Hyde vs Query2Doc](../m07-query-reformulation-e-prompt-enrichment/fc06-m07-a05-hyde-vs-query2doc.md) · [Resposta simples sem expansao na prtica](../m07-query-reformulation-e-prompt-enrichment/fc06-m07-a07-resposta-simples-sem-expansao-na-prtica.md) →
