---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Prompt Engineering"
modulo: "Query reformulation e prompt enrichment"
aula: 7
titulo: "Resposta simples sem expansao na prtica"
duracao: "03:54"
status: transcrita
conteudo_id: 16751
video_id: "2a187b36-e0b2-4db4-b49b-9440a990db1e"
temas: []
---

# Resposta simples sem expansao na prtica

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Prompt Engineering](../fc06-prompt-engineering.md) › [Query reformulation e prompt enrichment](fc06-m07-query-reformulation-e-prompt-enrichment.md)

← [ITER-RETGEN](../m07-query-reformulation-e-prompt-enrichment/fc06-m07-a06-iter-retgen.md) · [ITER-RETGEN na prática - parte 1](../m07-query-reformulation-e-prompt-enrichment/fc06-m07-a08-iter-retgen-na-pratica-parte-1.md) →

## Resumo da plataforma

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Agora quero mostrar algumas coisas na pr&aacute;tica para voc&ecirc; entender a ideia principal. Tenho tr&ecirc;s arquivos, mas na realidade s&atilde;o dois exemplos que quero trazer. Um &eacute; sobre o loop iterativo para obter uma resposta mais completa. O segundo exemplo &eacute; sobre como enriquecer uma pergunta ampla ou mal formulada, transformando-a em uma pergunta mais completa.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">O Iter-RetGen tem como objetivo trazer uma resposta mais completa. O Query Enrichment tem como objetivo trazer uma pergunta mais completa. S&atilde;o dois objetivos completamente diferentes: um gera respostas completas a partir de perguntas vagas; o outro melhora as pr&oacute;prias perguntas.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Vou explicar o que fiz. Tenho um exemplo chamado &quot;No Expansion&quot;. Basicamente, peguei um modelo GPT-4.0 (apesar de j&aacute; existirem vers&otilde;es mais recentes) e configurei uma temperatura um pouco mais alta para ele ser mais criativo. Utilizei um prompt gen&eacute;rico: &quot;Voc&ecirc; &eacute; um assistente na &aacute;rea de tecnologia. Responda &agrave; seguinte quest&atilde;o.&quot; Criei uma chain que envia o prompt para o LLM e obt&eacute;m a resposta final.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">A pergunta utilizada foi: &quot;Explain about LangChain and LangGraph&quot;. Vou executar este exemplo com &quot;python no_expansion.py&quot;. Aguardamos um pouco, pois n&atilde;o estou usando streaming.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">O GPT-4.0 traz informa&ccedil;&otilde;es interessantes: LangChain e LangGraph s&atilde;o ferramentas para facilitar o desenvolvimento, com LangChain tendo certos aspectos e LangGraph outros. Ele fornece um resumo.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Por&eacute;m, dependendo da situa&ccedil;&atilde;o, poder&iacute;amos querer mais detalhes. &Agrave;s vezes, estamos buscando um documento com nuances maiores para realizar uma busca mais aprofundada. O que recebemos aqui &eacute; basicamente o conte&uacute;do de uma resposta, que poderia ser cruzado com nosso banco de dados ou servir como resposta final para o usu&aacute;rio, que foi o caso.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">No pr&oacute;ximo v&iacute;deo, mostrarei a utiliza&ccedil;&atilde;o desses fluxos interativos para enriquecer esse tipo de resposta, e come&ccedil;aremos a ver as diferen&ccedil;as de como isso funciona.</span></p>

<div>&nbsp;</div>

## Transcrição

**[00:01]** Bom, pessoal, agora eu quero mostrar algumas coisas aqui na prática para você conseguir entender a ideia principal. Eu tenho três arquivos, mas, na realidade, são dois exemplos que eu quero trazer aqui para você. Um é sobre esse loop interativo para que eu consiga ter uma resposta mais completa, vamos dizer assim. E o segundo exemplo é como que eu consigo enriquecer uma pergunta onde eu tenha uma pergunta ampla, uma pergunta, vamos dizer, mal feita, e eu consiga terminar com uma pergunta mais completa. Então, o Iter aqui, o Ratjen, a ideia dele é trazer uma resposta mais completa. O Query Enrichment, o objetivo dele é trazer uma pergunta mais completa. Então, são duas coisas completamente diferentes em relação a objetivos aqui. Primeiro, é trazer uma resposta completa.

**[01:01]** com uma pergunta vaga. O outro é trazer uma pergunta completa com uma pergunta vaga. Então, um tem a ver em gerar perguntas, quer dizer, gerar respostas, e o outro tem a ver com melhorar as perguntas. E a gente vai fazer o seguinte, somente para você entender o que eu fiz. Eu tenho aqui um exemplo zero que eu chamei de No Expansion. O que isso significa? Basicamente, eu peguei aqui um modelo GPT-4.0, apesar de a gente já ter GPT-5 e tudo mais, Coloquei uma temperatura até um pouco mais alta para ele ser um pouquinho mais criativo. Mas perceba que eu coloquei um prompt genérico aqui com a gente, tá? Basicamente, o que eu tenho? Você é um assistente na área de tecnologia. Responda à seguinte questão.

**[01:56]** E depois, baseado nisso, eu criei um chain pegando o prompt, mandando para o LLM e pegando a resposta final. E aqui está a minha pergunta. Explain sobre lang chain e lang graph. Então, essa é a minha pergunta, onde eu tenho aqui a minha resposta quando eu executar. Então, vamos rodar esse cara aqui. Vou colocar Python. Tá? Zero aqui no Expansion. Vou dar um Enter. E agora eu vou receber uma resposta. E vamos aguardar essa resposta agora aqui, ele demora um pouquinho, eu não estou pegando informação v-streaming. Mas, se você perceber agora aqui, eu tenho um modelo muito bom, que é o GPT-4.0, e ele está trazendo informações interessantes. O LangChain e o LangRef são ferramentas para facilitar o desenvolvimento. O LangChain tem esses aspectos aqui, o LangRef tem esses aspectos, e trouxe aqui para mim um resumo e maravilha.

**[02:57]** Mas, dependendo da situação, eu poderia querer mais detalhes. Às vezes, eu não estou nem buscando por um documento maior. Mas, às vezes, eu estou buscando um documento com nuances maiores para eu fazer a minha busca. Perceba que... Isso aqui que a gente está recebendo, basicamente, é o conteúdo de uma pergunta. E o conteúdo dessa pergunta poderia ser cruzado agora com o nosso banco de dados, por exemplo. Ou ele poderia ser realmente uma resposta para o usuário final, que é o que aconteceu. A gente recebeu uma resposta aqui para o usuário final. No próximo vídeo, eu vou trazer aqui para você a utilização desses fluxos iterativos para conseguir enriquecer esse tipo de resposta, e a gente vai começar a ver um pouco a diferença de como isso funciona. Beleza? Então, vamos nessa!

---

← [ITER-RETGEN](../m07-query-reformulation-e-prompt-enrichment/fc06-m07-a06-iter-retgen.md) · [ITER-RETGEN na prática - parte 1](../m07-query-reformulation-e-prompt-enrichment/fc06-m07-a08-iter-retgen-na-pratica-parte-1.md) →
