---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Design Docs com IA"
modulo: "Engineering Guidelines"
aula: 3
titulo: "Seções sugeridas de um guideline"
duracao: "06:16"
status: transcrita
conteudo_id: 17227
video_id: "dd5d2fea-cc39-483d-b8a8-1f0c70ecda65"
temas: []
---

# Seções sugeridas de um guideline

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Design Docs com IA](../fc07-design-docs-com-ia.md) › [Engineering Guidelines](fc07-m07-engineering-guidelines.md)

← [Guidelines na era da IA](../m07-engineering-guidelines/fc07-m07-a02-guidelines-na-era-da-ia.md) · [Project Stack](../m07-engineering-guidelines/fc07-m07-a04-project-stack.md) →

## Resumo da plataforma

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">O v&iacute;deo anterior ficou meio longo, mas &eacute; importante que consigamos entender e explorar as possibilidades, compreender o que est&aacute; por tr&aacute;s e as vantagens de termos documentos desse tipo, ainda mais documentos extremamente especializados como estes.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Agora, o que normalmente encontramos em guidelines quando definimos a forma como o software ser&aacute; desenvolvido? Toda vez que pensamos em guidelines, precisamos considerar as conven&ccedil;&otilde;es de c&oacute;digo: como ser&aacute; desenvolvido, se usaremos tabs ou quatro espa&ccedil;os no Python, como nomear vari&aacute;veis, como comentar o c&oacute;digo. Tudo isso faz parte das guidelines.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">A estrutura do projeto tamb&eacute;m pode ser inclu&iacute;da, embora &agrave;s vezes seja mantida em documentos arquiteturais. Mas se quisermos destacar algo espec&iacute;fico, podemos trazer mais detalhes, falar sobre padr&otilde;es arquiteturais e linkar para documentos externos. Seguran&ccedil;a, testes, commits, Git, pull requests, performance, observabilidade &mdash; tudo isso pode estar nas guidelines.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">&Eacute; importante saber que, dependendo do projeto, voc&ecirc; n&atilde;o precisa ter tudo isso. Em alguns casos, vale a pena ter muito mais. Vou trazer algumas se&ccedil;&otilde;es de um template e mostrar o prompt de como isso funciona, para que voc&ecirc;s tenham um ponto de partida para criar guidelines nos seus projetos.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">S&atilde;o muitas se&ccedil;&otilde;es, n&atilde;o vou explicar cada uma profundamente, mas &eacute; importante que voc&ecirc;s tenham clareza das possibilidades. Algumas se&ccedil;&otilde;es podem ser opcionais, outras obrigat&oacute;rias, e voc&ecirc;s podem incluir outras.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Come&ccedil;amos com Core Principles: princ&iacute;pios claros que n&atilde;o devem ser quebrados durante o desenvolvimento. Dependendo do projeto, os princ&iacute;pios podem variar.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Depois, Setup e Inicializa&ccedil;&atilde;o: uma das coisas que a IA mais precisa saber &eacute; como subir e descer o ambiente, rodar scripts, fazer migra&ccedil;&otilde;es, etc.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Estrutura do Projeto: como est&aacute; organizado, uso de containers, Dockerfile, Docker Compose.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Conven&ccedil;&otilde;es de C&oacute;digo: nomenclatura, tipagem, fun&ccedil;&otilde;es, m&eacute;todos, tratamento de erros, concorr&ecirc;ncia e paralelismo, abstra&ccedil;&otilde;es e interfaces.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Testes: testes de unidade, mocks, testabilidade, testes de integra&ccedil;&atilde;o, estresse, carga.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Profiling e Diagn&oacute;sticos: como verificar se o software est&aacute; se comportando como esperado, rodar benchmarks, otimiza&ccedil;&otilde;es.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Seguran&ccedil;a: pontos cr&iacute;ticos a serem considerados.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Padr&otilde;es de C&oacute;digo: o que deve e o que n&atilde;o deve ser feito. Quando trabalhamos com IA, dar exemplos do que &eacute; bom e do que &eacute; ruim ajuda muito a dar clareza ao modelo.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Gerenciamento de Depend&ecirc;ncias: como lidar com pacotes, gerenciadores, etc.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Coment&aacute;rios e Documenta&ccedil;&atilde;o: como a IA deve comentar e documentar, e onde encontrar outras partes da documenta&ccedil;&atilde;o do software para fazer linkagem.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Banco de Dados: diretrizes para modelagem, consultas, etc.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Logs e Observabilidade: como estruturar logs, m&eacute;tricas, tracing.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Por fim, as Golden Rules &mdash; regras de ouro que amarram tudo o que foi dito. Com base nelas, podemos ter uma checklist pr&eacute;-commit. Na hora de desenvolver, a IA pode seguir essa checklist para garantir que est&aacute; mantendo a integridade do sistema e seguindo as conven&ccedil;&otilde;es.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">E as Refer&ecirc;ncias: links externos e internos que ajudam durante todo o processo.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Essas s&atilde;o algumas das se&ccedil;&otilde;es. Vamos olhar com mais calma daqui para frente, para vermos na pr&aacute;tica como tudo isso pode ser gerado.&nbsp;</span></p>

<div>&nbsp;</div>

## Transcrição

**[00:00]** Bom, pessoal, o vídeo anterior ficou meio longo, mas é importante que a gente consiga entender e explorar as possibilidades e entender o que está por trás, as vantagens de realmente a gente ter documentos desse tipo, ainda mais documentos extremamente especializados como esses aqui, tá? Agora, o que normalmente a gente tem em guidelines quando a gente vai editar a forma de como o nosso software vai ser desenvolvido, tá? Então, normalmente, Toda vez que a gente vai pensar em guidelines, a gente tem que pensar o seguinte... Como que eu vou gerar minhas convenções de código? Como que vai ser desenvolvido? Vão ser um tab no Python ou quatro espaços? Eu vou utilizar... qual forma de trabalhar com as variáveis, como que eu vou comentar o meu código. Então, tudo isso acaba, de forma geral, incluindo, fazendo parte dessas guidelines. Como que vai ser a estrutura do meu projeto? Eventualmente, as passas de como que isso pode ser organizado. Não necessariamente isso tem que ter nas guidelines, mas, eventualmente, você pode ter. Às vezes, a gente quer manter essa estrutura mais na parte arquitetural, mas, eventualmente, se eu quero ressaltar alguma coisa dentro daquela estrutura, eu posso trazer mais detalhes. Eu posso falar quais são os padrões arquiteturais e posso colocar de forma geral como isso pode ser feito, posso linkar isso para...

**[01:23]** um documento externo, como que eu vou trabalhar com segurança, como que eu vou fazer testes, como que eu vou fazer a parte de commit, git, pull requests, como que vai ser a parte de performance, observabilidade. Então, essas guidelines, elas podem ter tudo isso e mais um pouco. E também é importante você saber que Dependendo do projeto, você não precisa ter tudo isso. Dependendo do projeto, vale a pena você ter muito mais coisa, tá? Então, eu vou trazer aqui algumas sessões de um template, e eu vou mostrar pra vocês daqui a pouco esse template, o prompt de como que isso funciona, pra que você consiga ter um pouco mais de clareza e ter um ponto de partida pra você começar a criar as guidelines aí nos seus projetos, tá? Então, vamos lá. São bastante sessões, eu não vou ficar, obviamente, explicando profundamente cada uma delas, mas é importante que você consiga...

**[02:18]** que é uma clareza das possibilidades que você tem, e aí, eventualmente, tem sessões que podem ser opcionais, outras sessões, na sua opinião, podem ser obrigatórias, e também algumas outras sessões você pode incluir, tá? Então, core principles, ou seja, você pode trazer princípios muito claros que não devem nunca ser quebrados na hora que você tá fazendo o seu desenvolvimento, tá? Então, assim, Não tem como a gente negar que o software tem que trabalhar de um jeito, isso tem que funcionar dessa forma, ou seja, dependendo de como cada projeto funciona, eu posso ter princípios diferentes. A gente vai ver isso um pouquinho mais daqui pra frente. Outra coisa, como é que eu inicializo o meu projeto? Ou seja, uma das coisas que a IA mais precisa saber, como é que eu subo, como é que eu desço o ambiente? Como é que eu rodo os meus scripts? Como é que eu faço as minhas migrações? Como é que funciona tudo isso? Outra coisa, como é que funciona a estrutura do meu projeto? Eu vou trabalhar com container? Como é que funciona o meu container? Como é que funciona o meu Dockerfile? Como é que funciona o meu Docker Composer? Como é que eu vou trabalhar com convenções de nome? Como é que eu vou tipar as coisas? Como é que vai ser o processo de tipagens? Como é que eu vou trabalhar com as funções, com os métodos? Como é que eu vou tratar erro? Como é que eu vou trabalhar com concorrência e paralelismo?

**[03:28]** como que eu vou trabalhar com abstrações e interfaces, como que eu vou fazer testes de unidade, como é que eu vou fazer a parte de mocs, a parte de testabilidade, como é que eu vou trabalhar com testes de integração, como é que eu vou fazer testes de estresse, testes de carga, como que eu vou fazer a parte de profiling e diagnósticos do meu software pra ver se ele realmente está se comportando da forma como eu gostaria, como que eu consigo rodar benchmarks, como que eu posso dizer ali, como que eu devo otimizar o meu software, quais são os pontos de segurança que eu tenho que levar em consideração, quais são padrões de código. E quando eu falo padrões de código, pode ser o que deve ser feito, o que não pode ser feito. Quando a gente está trabalhando muito com o IA, Sempre dar exemplos do que pode, do que não pode, o que é ruim, o que é bom, ajuda muito pra dar mais clareza ali pro modelo, tá? Outro ponto importante é como é que eu trabalho com dependências, né? Ah, eu tô trabalhando com o gol, como é que eu vou trabalhar com as minhas dependências? Ah, eu tô trabalhando com...

**[04:28]** JavaScript, como é que eu vou utilizar as minhas dependências? Então, tem diversas formas de a gente olhar pra isso, né? Desde pacotes, gerenciadores e tudo mais. Comentários de documentação. Isso aí é muito importante. Como que a IA, ela comenta, como ela documenta, mas também onde estão outras partes da documentação do nosso software que ela pode utilizar pra fazer toda essa linkagem, tá? Como é que funciona a parte de banco de dados? Como é que funciona a parte de log e observabilidade? E aí, Existem algo que eu gosto de chamar de Golden Rules. O que são Golden Rules? São regras de ouro. Por quê? Essas regras vão, de forma geral, amarrar tudo o que a gente acabou de falar ali acima. E, baseado nisso, eu consigo ter o quê? Uma checklist antes de eu comitar qualquer coisa. Então, na hora que eu estou pedindo para ela desenvolver e eu falo, olha, sempre faça essas verificações, etc., olhe a minha checklist antes de comitar, sempre siga um pre-commit checklist. Ele vai poder olhar o modelo, o nosso agente, e ele vai fazer o seguinte, eu vou fazer todas essas verificações antes de fazer um comite para garantir que eu estou mantendo a integridade ali do meu sistema e estou seguindo as convenções. E outra parte que é importante, referências, essa parte de referências, ela pode fazer referências externas, referências entre o próprio projeto, para que você consiga ter realmente documentos, links tangíveis que vão te ajudar durante todo esse processo, tá? Então, aqui são algumas dessas sessões, a gente vai olhar isso com mais calma agora, daqui pra frente, pra que a gente veja na prática como é que tudo isso pode ser gerado. Então, vamos nessa!

---

← [Guidelines na era da IA](../m07-engineering-guidelines/fc07-m07-a02-guidelines-na-era-da-ia.md) · [Project Stack](../m07-engineering-guidelines/fc07-m07-a04-project-stack.md) →
