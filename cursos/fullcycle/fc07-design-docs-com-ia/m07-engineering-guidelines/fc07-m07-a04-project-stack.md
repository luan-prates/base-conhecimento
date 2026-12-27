---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Design Docs com IA"
modulo: "Engineering Guidelines"
aula: 4
titulo: "Project Stack"
duracao: "02:35"
status: transcrita
conteudo_id: 17228
video_id: "29fa9b72-512b-4731-80d9-81a9349025cc"
temas: []
---

# Project Stack

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Design Docs com IA](../fc07-design-docs-com-ia.md) › [Engineering Guidelines](fc07-m07-engineering-guidelines.md)

← [Seções sugeridas de um guideline](../m07-engineering-guidelines/fc07-m07-a03-secoes-sugeridas-de-um-guideline.md) · [Documento como um todo e pre-commit](../m07-engineering-guidelines/fc07-m07-a05-documento-como-um-todo-e-pre-commit.md) →

## Resumo da plataforma

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Agora para continuarmos de onde paramos, tenho alguns exemplos de guidelines que gerei. Depois mostrarei como voc&ecirc;s podem aplicar no dia a dia e algumas dicas para n&atilde;o partirem do zero. O ponto mais importante em rela&ccedil;&atilde;o a tudo isso &eacute; conseguir entender o que &eacute; relevante ter no seu projeto ou n&atilde;o.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Obviamente, o que vou apresentar &eacute; um exemplo, mas &eacute; um exemplo que poderia ser claramente utilizado em um projeto real. Uma das coisas importantes que gosto de resumir logo de cara &eacute; a stack. Ao bater o olho, a IA precisa saber imediatamente o que est&aacute; sendo utilizado. E por que digo isso? Porque n&atilde;o &eacute; necess&aacute;rio dar super detalhes de como aquele framework funciona. Imagine que vou criar guidelines para Java com Spring. O ecossistema do Spring &eacute; gigantesco. O ponto aqui &eacute; ter clareza: quando olhamos para isso, j&aacute; temos uma vers&atilde;o muito clara do que foi especificado, baseado no meu prompt.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Qual ORM ser&aacute; utilizado? Qual framework web? Como ser&atilde;o feitos os testes? Como trabalhar com o banco de dados? Nesses casos, percebam que tenho a biblioteca e o link para os projetos, o que facilita eventuais refer&ecirc;ncias para que a IA consiga buscar documenta&ccedil;&otilde;es quando precisar fazer consultas e coisas do tipo.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Outros pontos importantes, neste caso espec&iacute;fico com Go, s&atilde;o os itens que devem ser inclu&iacute;dos na hora de desenvolver: formata&ccedil;&atilde;o, linting, logs, build, entre outros. Por que alguns campos aparecem como &quot;auto-populated&quot;? Isso &eacute; baseado no comando e no prompt que utilizei, onde passo explicitamente o que ser&aacute; usado. Quando n&atilde;o passo, ele assume como padr&atilde;o as boas pr&aacute;ticas comuns.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">A stack &eacute; o primeiro ponto que qualquer desenvolvedor ou intelig&ecirc;ncia artificial, ao olhar, consegue identificar: &quot;&Eacute; assim que eles est&atilde;o trabalhando, s&atilde;o essas bibliotecas, esses padr&otilde;es&quot;. Est&aacute; tudo ok. A partir da&iacute;, seguiremos com outros pontos. Alguns ser&atilde;o analisados de forma mais aprofundada, outros apenas superficialmente. Mas &eacute; importante entender como cada coisa come&ccedil;a a se encaixar no dia a dia.</span></p>

<div>&nbsp;</div>

## Transcrição

**[00:00]** Bom pessoal, agora pra gente continuar de onde parou, eu tenho alguns exemplos de algumas guidelines que eu gerei, depois eu vou mostrar pra você como você pode aplicar no seu dia a dia e algumas dicas pra você realmente não partir do zero. Agora, qual que é o ponto mais importante em relação a tudo isso? É você conseguir entender o que é importante você ter no seu projeto ou não. Obviamente, aqui é um exemplo, mas é um exemplo que poderia ser claramente utilizado dentro de um projeto. Então, uma das coisas importantes que eu gosto de resumir logo de cara. Stack. Aí, a bater o olho, ela tem que saber o que você está utilizando ali de cara, tá? E o porquê que eu estou dizendo isso? Porque você não precisa, necessariamente, dá super detalhezinhos de como que aquele framework funciona. Porque imagina que eu vou dar guidelines de Java e daí eu tô falando que eu tô trabalhando com Spring. Meu, o ecossistema do Spring é gigante, tá? Então, o ponto importante aqui é a gente ter clareza de que quando a gente olha pra isso, eu já tenho uma versão muito clara. O que que tá sendo... o que que foi especificado, se foi baseado no meu prompt, tá?

**[01:09]** Mas qual o RM que eu vou utilizar? Qual o framework web que eu vou trabalhar? Como que eu vou testar? Como que eu vou trabalhar com o banco de dados? Então, nesses casos aqui, perceba que eu tenho a minha biblioteca, o link para os projetos, que vão facilitar eventuais referências para que a IA consiga buscar documentações quando ela precisar fazer fetches e coisas desse tipo. Outra coisa aqui são outras... pontos mais populares nesse caso aqui com o Go, que isso deve ser incluído na hora de você trabalhar para a parte de desenvolver. Então, como que eu trabalho com formatação, linting, a parte de log, a parte de build e tudo mais. Por que aqui está como auto-populated? Isso é muito mais baseado no comando, no prompt que eu acabei colocando, porque aqui eu passo explícito o que eu vou utilizar e aqui ele parte do princípio que, se eu não passei, ele vai utilizar isso aqui como padrão, como boas práticas para serem utilizados. Então, stack é o nosso Primeiro ponto que qualquer desenvolvedor ou inteligência artificial que olhar consegue bater o olho e saber, olha, é assim que eles estão trabalhando, são essas bibliotecas, são esses padrões aqui e está tudo ok. Beleza? Aí a gente vai seguir com outros pontos, obviamente alguns pontos a gente vai olhar de uma forma mais profunda, alguns outros pontos a gente vai mais bater o olho, mas é importante você entender como cada coisa começa a se encaixar ali no dia a dia.

---

← [Seções sugeridas de um guideline](../m07-engineering-guidelines/fc07-m07-a03-secoes-sugeridas-de-um-guideline.md) · [Documento como um todo e pre-commit](../m07-engineering-guidelines/fc07-m07-a05-documento-como-um-todo-e-pre-commit.md) →
