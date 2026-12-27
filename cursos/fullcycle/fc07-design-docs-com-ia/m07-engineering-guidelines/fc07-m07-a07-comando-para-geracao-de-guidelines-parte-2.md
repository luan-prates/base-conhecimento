---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Design Docs com IA"
modulo: "Engineering Guidelines"
aula: 7
titulo: "Comando para geracao de guidelines - Parte 2"
duracao: "05:12"
status: transcrita
conteudo_id: 17231
video_id: "2b810c79-7c85-47f5-8f39-a9bb46753c48"
temas: []
---

# Comando para geracao de guidelines - Parte 2

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Design Docs com IA](../fc07-design-docs-com-ia.md) › [Engineering Guidelines](fc07-m07-engineering-guidelines.md)

← [Comando para geracao de guidelines - Parte 1](../m07-engineering-guidelines/fc07-m07-a06-comando-para-geracao-de-guidelines-parte-1.md) · [Gerando guidelines na prática](../m07-engineering-guidelines/fc07-m07-a08-gerando-guidelines-na-pratica.md) →

## Resumo da plataforma

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Est&aacute;vamos na fase de pesquisa, que &eacute; um ponto importante. Tive essa fase inicial para chegar ao relat&oacute;rio final. Tenho a fase 1, onde fa&ccedil;o toda a pesquisa, e tenho esta outra parte aqui, que ser&aacute; extremamente importante. No final das contas, ela consiste em fazer uma an&aacute;lise e um planejamento de como escolher o que entra e o que n&atilde;o entra na aplica&ccedil;&atilde;o.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Por que estou dizendo isso? Porque algumas linguagens, dependendo da situa&ccedil;&atilde;o, trabalham muito com concorr&ecirc;ncia, ent&atilde;o isso precisa estar presente. Outras linguagens envolvem muito o trabalho com containers. Se fizer sentido, incluo Docker. Trago diversas se&ccedil;&otilde;es e algumas delas s&atilde;o opcionais. Baseado nessas se&ccedil;&otilde;es, ele precisa elencar e verificar: ser&aacute; que preciso ter Docker? Ser&aacute; que a parte de tipagem faz sentido? Coloquei todas essas partes para avaliar se realmente faz sentido ter em determinada linguagem. Dependendo da linguagem, pode n&atilde;o fazer sentido ter a parte de benchmarks.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">No final, ele calcula quantas se&ccedil;&otilde;es ficaram e cria um mapeamento de numera&ccedil;&atilde;o para identificar quais s&atilde;o as se&ccedil;&otilde;es. Depois, documenta as decis&otilde;es, explicando por que est&aacute; fazendo aquilo, e finaliza o Project Stack, os par&acirc;metros e tudo mais. Nesse ponto, ele j&aacute; tem quase tudo para come&ccedil;ar: as se&ccedil;&otilde;es, a pesquisa, os detalhes, as vers&otilde;es, a linguagem.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">E aqui est&aacute; a grande pegadinha que mencionei anteriormente. Por isso, na fase 3, temos a Gera&ccedil;&atilde;o de Conte&uacute;do em M&uacute;ltiplas Fases. Por qu&ecirc;? Porque preciso gerar esse documento de forma parcial, caso contr&aacute;rio, corremos o risco de estourar a mem&oacute;ria ou gerar arquivos grandes demais de uma vez. Ent&atilde;o, defini que a documenta&ccedil;&atilde;o deve ser gerada separando em pelo menos quatro subfases, mantendo cada parte abaixo de 32 mil tokens. Trinta e dois mil tokens &eacute; um limite razo&aacute;vel. Voc&ecirc;s podem testar com seus modelos; nos meus testes, funcionou bem dessa forma.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Coloquei tamb&eacute;m que cada se&ccedil;&atilde;o tem entre 30 e 50 linhas. Foram muitos detalhes, e preciso que entendam: deu muito trabalho fazer isso funcionar. Obviamente, n&atilde;o &eacute; o comando perfeito, mas ele faz com que voc&ecirc;s n&atilde;o partam do zero, e &eacute; isso que quero transmitir e dar clareza.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">As regras gerais incluem: numerar, verificar qualidade, consist&ecirc;ncia, autenticidade espec&iacute;fica da linguagem (conven&ccedil;&otilde;es, boas pr&aacute;ticas), completude, e assim por diante. Ele vai separando fase a fase, se&ccedil;&atilde;o por se&ccedil;&atilde;o, at&eacute; chegar ao documento de checklist.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Essa checklist n&atilde;o &eacute; a de pr&eacute;-commit, &eacute; uma valida&ccedil;&atilde;o final de tudo o que foi gerado. Ele passa revalidando e, no final, verifica se o documento est&aacute; entre 1.000 e 1.500 linhas. Por qu&ecirc;? Porque, na maioria das vezes que testei, mesmo pedindo para gerar um documento com menos de 1.500 linhas, ao dar os ap&ecirc;ndices, o documento acabava indo para 2.000, 2.500, 3.000 linhas. Quando chega na checklist final, ele v&ecirc; que deveria ter at&eacute; 1.500 e tem 2.000. Ent&atilde;o, ele identifica onde h&aacute; muita verbosidade e simplifica para caber nesse limite.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">&Eacute; um comando extenso, com muitos detalhes, exemplos e um template final. S&atilde;o muitas linhas tamb&eacute;m, mas &eacute; aquele tipo de documento que voc&ecirc; gera uma vez e n&atilde;o fica alterando o tempo todo.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Ent&atilde;o, aqui est&aacute; o comando. Para entender como ele funciona, vou dar um exemplo rodando agora. Obviamente, n&atilde;o preciso esperar, mas quero que voc&ecirc;s tenham a ideia de como podem utiliz&aacute;-lo. Provavelmente, voc&ecirc;s v&atilde;o pegar esse comando e rodar em qualquer tipo de agente, e ele vai funcionar da mesma forma.</span></p>

<p><br />
&nbsp;</p>

## Transcrição

**[00:00]** Bom, pessoal. Então, a gente estava nessa fase de pesquisa, né? Então, esse é um ponto importante. Então, eu tive essa minha fase inicial, né? Para eu ter o meu report final. Eu tenho a minha fase 1, onde eu tenho que fazer toda a minha pesquisa. E eu tenho essa minha outra parte aqui, tá? Que ela vai ser extremamente importante. Que vai ser o quê no final das contas? eu consegui fazer uma análise e um planejamento de como que... eu vou escolher o que entra e o que não entra ali na minha aplicação, tá? Por que que eu tô dizendo? Porque tem linguagens que, dependendo da situação, trabalham muito com concorrência. Então vai ter que ter... Ah, tem linguagens que eu vou trabalhar ou falo muito sobre containers. Então, se faz sentido, tá? No parque de container vai ter Docker. Então, eu trago aqui diversas seções, tá? E eu falo que Algumas dessas seções são opcionais. Então, baseado nessas seções, ele vai ter que elencar e ver. Será que eu preciso ter docker? Será que a parte de tipagem faz sentido? Então, eu coloquei todas essas partes aqui para ver se realmente...

**[01:20]** Faz sentido ter isso em determinada linguagem. Dependendo de uma linguagem, não faz sentido ter a parte de benchmarks. E aí, no final, ele vai calcular quantas sessões ficaram, e aí ele vai criar um mapeamento de numeração para saber quais são as sessões. Depois, ele vai documentar as decisões, por que ele está fazendo isso, e aí ele vai finalizar ali o Project Stack, os parâmetros e tudo mais, e agora ele tem todas as sessões, ele tem a pesquisa, ele já tem os detalhes, as versões, a linguagem, então basicamente a partir daqui ele já tem quase tudo para ele começar. E aqui que é a grande pegadinha que eu tinha falado pra você, né? Por isso que tá aqui, ó, fase 3, Multiphase Content Generation. Por quê? Porque...

**[02:08]** Eu preciso gerar esse documento de forma parcial, porque senão vai dar ruim na hora de estourar a memória, na hora de gerar arquivos tão grandes dessa forma. Então, eu coloquei que um output para gerar a documentação, separar ele pelo menos em quatro subfases para fazer a geração, e que ele fique embaixo de 32 mil tokens. Nossa Wesley, 32 mil tokens é... Você pode testar, depois você vê com o seu modelo, com todos que eu testei, funcionou bem dessa forma. E aí eu coloquei, olha, pra todas as fases, cada sessão tem 30, 50 lins, então foi detalhes e galera, você tem que entender assim, deu muito trabalho pra fazer isso funcionar, obviamente não é o comando perfeito, mas faz com que você não parta do zero e é isso que eu quero trazer e dar clareza pra você em relação a isso, tá?

**[02:56]** as regras gerais. Então, eu numero, depois eu verifico a qualidade, depois eu verifico a consistência, depois eu verifico a parte de Language Specific Authenticity. Na realidade, ele verifica as convenções, as boas práticas e tudo mais, a parte de completeness, e aí vai todas aquelas partes gigantes dos nossos documentos. Então, aí ele vai separando fase a fase, sessões por sessões, em relação a tudo isso, até chegar no documento do checklist. E esse documento do checklist é uma validação final. Então, o que é essa validação? Não é aquela checklist de pré-commit, não, tá? É o quê? É uma validação final de tudo que ele gerou, ele vai passar revalidando.

**[03:48]** E o mais interessante é que nessa checklist, no final, ele vai verificar a história entre 1.000 e 1.500 linhas. O porquê? Porque, na maioria das vezes que eu testei, mesmo lá em cima eu tendo pedido para ele gerar um documento com menos de 1.500 linhas, na hora que ele vai dando o append, às vezes o documento vai para 2.000, 2.500 linhas, 3.000 linhas ou coisas desse tipo. Aí, quando eu falo que o documento, nessa final checklist, que ele tem que ter entre 1.000 e 1.500, ele vai olhar aquilo e ele vai falar, opa, era pra ter até 1.500 e eu tenho 2.000. Então, deixa eu ver onde tem muita verbosidade e deixa eu simplificar pra fazer caber nessa quantidade de linhas, tá? E aí, ele vai fazer aqui e ele vai, então, resumir o que a gente tem que fazer, tá? Então...

**[04:35]** É um comando, é bastante coisa, depois você pode olhar, aí tem exemplos, aí tem o template final, ou seja, é algo bem grande, tem bastante linhas também esse documento, mas é aquele tipo de documento que você gera uma vez e você não fica mudando o tempo todo, tá? Então, tá aqui esse comando pra gente... entender como é que esse cara funciona eu vou dar um exemplo rodando ele agora obviamente eu não preciso esperar mas eu queria só que você tivesse a ideia de como que você pode utilizar e novamente provavelmente você pegar esse comando e rodar em qualquer tipo de agente já esse cara vai funcionar ali da mesma forma

---

← [Comando para geracao de guidelines - Parte 1](../m07-engineering-guidelines/fc07-m07-a06-comando-para-geracao-de-guidelines-parte-1.md) · [Gerando guidelines na prática](../m07-engineering-guidelines/fc07-m07-a08-gerando-guidelines-na-pratica.md) →
