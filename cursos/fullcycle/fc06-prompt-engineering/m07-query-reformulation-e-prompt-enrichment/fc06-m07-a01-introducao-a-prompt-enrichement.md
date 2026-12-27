---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Prompt Engineering"
modulo: "Query reformulation e prompt enrichment"
aula: 1
titulo: "Introdução a Prompt Enrichement"
duracao: "02:24"
status: transcrita
conteudo_id: 16745
video_id: "acda894e-3faa-4bd9-bd49-3dbfd735fc03"
temas: []
---

# Introdução a Prompt Enrichement

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Prompt Engineering](../fc06-prompt-engineering.md) › [Query reformulation e prompt enrichment](fc06-m07-query-reformulation-e-prompt-enrichment.md)

← [Concluindo](../m06-gestao-e-versionamento-de-prompt/fc06-m06-a17-concluindo.md) · [Necessidades para reformulação e enriquecimento de prompts](../m07-query-reformulation-e-prompt-enrichment/fc06-m07-a02-necessidades-para-reformulacao-e-enriquecimento.md) →

## Resumo da plataforma

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Neste cap&iacute;tulo vamos entrar em um assunto muito importante e que, &agrave;s vezes, acaba sendo subestimado quando trabalhamos com intelig&ecirc;ncia artificial. Vamos falar sobre Query Reformulation e Prompt Enrichment. O que isso significa? Muitas vezes gastamos muito dinheiro trabalhando com IA por um &uacute;nico motivo: o usu&aacute;rio final chega e faz uma pergunta mal formulada. Vamos imaginar que o usu&aacute;rio final cria um prompt mal estruturado.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Quando isso acontece, voc&ecirc; recebe informa&ccedil;&otilde;es que n&atilde;o s&atilde;o claras o suficiente ou que n&atilde;o cont&ecirc;m todo o material necess&aacute;rio. Isso faz com que o usu&aacute;rio continue iterando com o sistema e, no final das contas, ele acaba gastando muitos tokens. Existe ainda um problema que pode ser pior: o usu&aacute;rio n&atilde;o fica satisfeito com a resposta que recebeu e continua culpando o sistema.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Ent&atilde;o, o nosso objetivo aqui &eacute; pensar da seguinte forma: como podemos ajudar esse usu&aacute;rio a obter respostas melhores da IA, mesmo sabendo que ele far&aacute; perguntas, entre aspas, erradas ou incompletas. Os dois aspectos que quero apresentar hoje est&atilde;o relacionados a como reformular perguntas, principalmente quando precisamos busc&aacute;-las em ambientes externos, trazendo as informa&ccedil;&otilde;es mais relevantes.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Ao mesmo tempo, veremos como aplicar t&eacute;cnicas para melhorar o prompt e, assim, obter respostas mais qualificadas. Esse ser&aacute; exatamente o objetivo que vamos tratar aqui hoje. Tamb&eacute;m apresentarei alguns exemplos pr&aacute;ticos com c&oacute;digo para que voc&ecirc; consiga entender melhor essa diferen&ccedil;a. Ent&atilde;o, vamos come&ccedil;ar. No pr&oacute;ximo v&iacute;deo, vamos iniciar a discuss&atilde;o desses aspectos.</span></p>

<p>&nbsp;</p>

## Transcrição

**[00:00]** Bom, pessoal, nesse capítulo a gente vai entrar num assunto, mas ele é muito, muito importante e, às vezes, ele acaba sendo subestimado quando a gente vai trabalhar com inteligência artificial. Então, a gente vai falar hoje sobre Query, Reformulation e Prompt Enrichment. O que isso significa? Muitas vezes, a gente gasta muito dinheiro trabalhando com IA por um único motivo. o usuário final chega e faz uma pergunta, uma pergunta, vamos dizer assim, mal feita. Vamos imaginar que o usuário final faz um prompt mal feito. E quando você tem um prompt mal feito, você vai receber informações não claras o suficiente, ou com todo o material que você precisa, e isso vai fazer com que o usuário continue e continue iterando, com o seu sistema e, no final das contas, ele acaba gastando, inclusive, muitos tokens ou, até mesmo, um problema que, às vezes, acaba sendo pior. Ele não fica contente com a resposta que ele recebeu e ele vai continuar culpando o seu sistema. Então, o nosso objetivo agora aqui é pensar da seguinte forma, como que eu consigo fazer algo para ajudar esse usuário a conseguir pegar respostas melhor da IA, mesmo sabendo que ele vai fazer perguntas, entre aspas, erradas ou incompletas. Então, os dois aspectos que eu quero trazer aqui hoje para você é em relação a como eu consigo reformular

**[01:44]** perguntas, e principalmente para que a gente consiga buscar essas perguntas em ambientes externos e conseguir, vamos dizer assim, trazer as informações mais relevantes, mas, ao mesmo tempo, como que eu consigo trabalhar com técnicas para fazer com que o meu prompt melhore, para eu trazer respostas melhores. Então, o nosso objetivo, que a gente vai tratar aqui, Hoje vai ser exatamente esse. Eu também vou te dar alguns exemplos práticos ali, com código, para que você consiga entender um pouco essa diferença. Fechou? Então, vamos nessa. No próximo vídeo, a gente vai começar a falar desses aspectos.

---

← [Concluindo](../m06-gestao-e-versionamento-de-prompt/fc06-m06-a17-concluindo.md) · [Necessidades para reformulação e enriquecimento de prompts](../m07-query-reformulation-e-prompt-enrichment/fc06-m07-a02-necessidades-para-reformulacao-e-enriquecimento.md) →
