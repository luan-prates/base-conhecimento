---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Design Docs com IA"
modulo: "Engineering Guidelines"
aula: 9
titulo: "Classificação de Documentos e Considerações finais"
duracao: "06:47"
status: transcrita
conteudo_id: 17233
video_id: "ad681a6d-0759-4939-8d48-7ae9a8df0fc6"
temas: []
---

# Classificação de Documentos e Considerações finais

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Design Docs com IA](../fc07-design-docs-com-ia.md) › [Engineering Guidelines](fc07-m07-engineering-guidelines.md)

← [Gerando guidelines na prática](../m07-engineering-guidelines/fc07-m07-a08-gerando-guidelines-na-pratica.md)

## Resumo da plataforma

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Antes de finalizarmos esta disciplina sobre Design Docs, acho que vale a pena ter em mente e ter clareza sobre as categorias de Design Docs que podemos aplicar. Nosso foco aqui &eacute; o desenvolvimento, somos desenvolvedores, ent&atilde;o nosso principal ponto &eacute; o que mais utilizamos no mundo do desenvolvimento. Por outro lado, existem categorias que n&atilde;o est&atilde;o necessariamente ligadas ao desenvolvimento, mas que precisamos saber que, indiretamente, esses documentos podem existir.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Por conta disso, gerei uma categoriza&ccedil;&atilde;o apenas para que voc&ecirc;s entendam os tipos de documento que podem existir e com os quais podem se deparar. Alguns desses documentos continuaremos vendo ao longo do curso, em outras disciplinas, mas o principal ponto &eacute; que voc&ecirc;s tenham mais clareza.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Separei as categorias da seguinte forma:</span></p>

<ul>
	<li dir="ltr">
	<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; font-size:13pt">Documenta&ccedil;&otilde;es de Produto (n&atilde;o s&atilde;o exatamente design docs, na maioria das vezes):</span></p>
	</li>
	<li dir="ltr">
	<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; font-size:13pt">Relevantes: PRD (Product Requirements Document)</span></p>
	</li>
	<li dir="ltr">
	<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; font-size:13pt">Secund&aacute;rios: User Stories e Epics (dependem muito da &aacute;rea de produto)</span></p>
	</li>
	<li dir="ltr">
	<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; font-size:13pt">Legados: FRD (Functional Requirements Document), cujo uso hoje n&atilde;o &eacute; t&atilde;o ativo</span></p>
	</li>
</ul>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Design e Arquitetura:</span></p>

<ul>
	<li dir="ltr">
	<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; font-size:13pt">Relevantes: High-Level Design, Feature Design Doc, ADR (Architecture Decision Records), Modelo C4</span></p>
	</li>
	<li dir="ltr">
	<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; font-size:13pt">Emergentes: AI Design Docs e Prompt Specs. Esses s&atilde;o documentos que antes n&atilde;o existiam e agora come&ccedil;am a surgir exatamente para que possamos desenvolver e desenhar aplica&ccedil;&otilde;es utilizando IA. Vamos explorar isso quando abordarmos workflows com IA.</span></p>
	</li>
	<li dir="ltr">
	<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; font-size:13pt">Secund&aacute;rios: RFCs (Request for Comments) &mdash; embora sejam extremamente importantes, especialmente em projetos open source, muitas defini&ccedil;&otilde;es s&atilde;o feitas apenas atrav&eacute;s de RFCs, n&atilde;o necessariamente via ADRs. Outro documento secund&aacute;rio, e raro de encontrar com clareza nas empresas, &eacute; o Low-Level Design, pois os projetos mudam t&atilde;o rapidamente que esse tipo de documento pode ficar obsoleto facilmente.</span></p>
	</li>
	<li dir="ltr">
	<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; font-size:13pt">Legados: TRD (Technical Reference Document) e LLD no formato RUP, que eram utilizados antigamente.</span></p>
	</li>
</ul>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Documentos de Conhecimento e Refer&ecirc;ncia:</span></p>

<ul>
	<li dir="ltr">
	<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; font-size:13pt">Relevantes: Engineering Guidelines (que acabamos de ver) e Security Design Doc</span></p>
	</li>
	<li dir="ltr">
	<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; font-size:13pt">Emergentes: Documentos de como trabalhar com Evaluation</span></p>
	</li>
	<li dir="ltr">
	<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; font-size:13pt">Legados: Test Plan e Test Case formal &mdash; antigamente muito utilizados para planejamento de testes, especialmente na &aacute;rea de QA. Embora os processos de teste continuem importantes, esses documentos espec&iacute;ficos s&atilde;o bastante datados.</span></p>
	</li>
</ul>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Documentos Operacionais e de Infraestrutura:</span></p>

<ul>
	<li dir="ltr">
	<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; font-size:13pt">Operacionais relevantes: Runbooks e Playbooks, que orientam como executar a aplica&ccedil;&atilde;o em produ&ccedil;&atilde;o e o que fazer quando algo d&aacute; errado.</span></p>
	</li>
	<li dir="ltr">
	<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; font-size:13pt">Operacionais emergentes: Documentos de Observabilidade &mdash; antigamente n&atilde;o se falava nisso, hoje &eacute; item obrigat&oacute;rio, mas ainda n&atilde;o vemos documenta&ccedil;&otilde;es t&atilde;o espec&iacute;ficas sobre o tema. Abordaremos isso ao longo do curso, inclusive na parte de SRE.</span></p>
	</li>
	<li dir="ltr">
	<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; font-size:13pt">Infraestrutura secund&aacute;rios: Design Docs focados em infraestrutura e documentos sobre CI/CD. Coloco como secund&aacute;rios porque, no ponto de vista do desenvolvimento, n&atilde;o somos necessariamente os respons&aacute;veis pela cria&ccedil;&atilde;o da infraestrutura. Obviamente, se voc&ecirc; atua como DevOps ou SRE, isso &eacute; diferente, mas no contexto de codifica&ccedil;&atilde;o, esses documentos s&atilde;o secund&aacute;rios.</span></p>
	</li>
</ul>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Essa categoriza&ccedil;&atilde;o &eacute; baseada na minha experi&ecirc;ncia ao longo dos anos e em conversas com pessoas de grandes empresas. N&atilde;o espero que 100% das pessoas concordem com essa categoriza&ccedil;&atilde;o ou com os documentos listados, mas acredito que traga uma vis&atilde;o clara do que &eacute; mais relevante quando falamos de documenta&ccedil;&atilde;o.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Ao longo do curso, vamos esbarrar em diversos desses documentos, e essa vis&atilde;o categorizada vai fazer sentido, independentemente do momento da jornada do seu projeto.</span></p>

<p dir="ltr" style="text-align:justify"><span style="background-color:transparent; color:rgb(0, 0, 0); font-family:arial,sans-serif; font-size:13pt">Espero que tenham curtido. Tudo de bom e at&eacute; a pr&oacute;xima!</span></p>

<div>&nbsp;</div>

## Transcrição

**[00:01]** Bom, pessoal, e antes de a gente finalizar, então, essa nossa disciplina aí de Design Docs, o que eu acho que vale a pena é você conseguir, pelo menos, ter na sua mente e ter uma clareza muito grande de quais categorias a gente pode aplicar os Design Docs, tá? No nosso caso aqui, a gente... nós somos desenvolvedores, tá? Então, o nosso principal ponto é o que a gente mais vai utilizar no mundo desenvolvimento. Por outro lado, existem categorias que não estão necessariamente ligadas com desenvolvimento, mas que nós podemos e a gente tem que saber que, indiretamente, esses documentos podem existir. Então, por conta disso, eu gerei aqui uma categorização somente para você entender os tipos de documento que podem existir, que você possa trombar. Alguns desses documentos a gente vai continuar vendo ao longo do curso e tudo mais em outras disciplinas.

**[00:51]** mas eu acho que o principal ponto aqui é que você tenha um pouco mais de clareza. Então, se você olhar, eu separei aqui por documentações de produto, não são design docs, na maioria das vezes, design e arquitetura, documentos de conhecimento e referência, documentos da parte operacional e de infraestrutura, tá? Então, se olhar aqui a parte de produto, eu separei aqui documentos que são mais relevantes, ou seja, PRDs, que é Product Requirements Document, documentos secundários, que é user stories e epics, depende muito da área realmente de produto, e também documentações que eu resolvi chamar de legadas, mas principalmente porque o uso dela no dia de hoje não é algo tão ativo, tá? Ou seja, nesse caso aqui, FRD, Functional Requirements Document, tá?

**[01:36]** Aqui em Design e Arquitetura, olha só, eu coloquei como relevante High-Level Design, Feature Design Doc, ADR, que é Architecture Decision Records, modelo C4, aqui para a gente. Coloquei também Emergentes, AI Design Docs e Prompt Specs. A gente vai começar a olhar esses tipos de documento e, no final das contas, a gente vai ver muito isso quando nós tivermos workflows para a gente trabalhar com IA. Então, isso na prática vai fazer muito mais sentido, mas são documentos que antes não existiam e agora a gente já está começando a ter exatamente para quê? Para que a gente consiga desenvolver utilizando o IA e a gente consiga desenhar nossa aplicação utilizando o IA. A gente também tem documentos secundários, ou seja, RFCs, apesar de ser um documento extremamente importante. Eu até coloquei um asterisco aqui. Muitos projetos open source, muitas das definições desse projeto são feitas apenas através de RFCs e não necessariamente através de Architecture Decision Records. Então, é importante colocar. Outro documento que é importante, mas é secundário, raramente você vai ver, é o Low-Level Design.

**[02:43]** Eu acho que é difícil você encontrar uma empresa que tenha esse documento com uma clareza muito grande, principalmente porque os projetos mudam tão rapidamente que esses documentos podem acabar, não digo nem facilmente ficando utilizados, mas a gente muda de ideia muito rapidamente na hora que a gente desenvolve. E aqui, documentos, outros caras que são legados, que é o TRD, Technical Reference Document, LLD, com o ML no formato do RUP, que a gente trabalhava antigamente. E aí, documentos de conhecimento e referência, ou seja, Engineering Guidelines, que foi o que a gente acabou de ver, e a gente tem Security Design Doc, Emergence, a gente tem documentos de como que a gente trabalha com Evaluation. documentos de referência também, legados, test plan and test case formal, ou seja, como que a gente organiza toda essa parte de planejamento de testes, etc. Antigamente isso era muito utilizado, não que a gente não tenha processos de teste, principalmente na área de QA, Mas é super importante a gente entender que esses documentos de planejamento de teste, esses caras aqui especificamente, eram caras que eram muito utilizados no passado. Novamente, não que você não precise ou que você não tenha documento de teste, mas especificamente esses caras, eles são caras bem passados. E aí, documentos operacionais, runbooks e playbooks, ou seja, como que...

**[04:09]** eu executo a minha aplicação quando eu vou colocá-la em produção, o que eu tenho que fazer quando alguma coisa dê errado, por exemplo. Outros documentos operacionais são emergentes, documentos de observabilidade, ou seja, antigamente a gente não tinha, e agora, cada vez mais, observabilidade já está virando arroz com feijão, já antigamente... não era algo tão falado, as coisas começaram a ser implementadas e tudo mais, e hoje em dia já virou mundo real, mas você não vê tão claramente documentações tão específicas sobre observabilidade. Mas, indo para essa área mais operacional, inclusive essa parte de SRE, inclusive a gente vai falar sobre isso ao longo do curso, Esses documentos são extremamente importantes também. E a gente tem também documentos de infraestrutura, e eu estou colocando aqui como secundários, porque a gente pode ter, inclusive, documentos de design docs só focado em infraestrutura e também documentos de como é que funciona a parte de CI e CD. E por que eu coloquei como secundário? Pessoal, só para vocês entenderem, tá?

**[05:14]** Eu tô colocando aqui, primeiro, no meu ponto de vista e no ponto de vista do mundo do desenvolvimento. Ou seja, por que eu não coloquei documento primário de infraestrutura? Porque nós desenvolvedores, nós não somos responsáveis pela criação necessariamente da infraestrutura. Obviamente, você for um desenvolvedor, trabalha na área de DevOps, faz parte da área, sei lá, de SRE da sua empresa e tudo mais, você faz os seus provisionamentos, faz gerações e organizações dos seus terraformes da vida e tudo mais, É uma outra história, mas pensando em codificação, tá? Esses documentos, pra gente, eles são secundários, tá? Então, somente uma forma de categorizar, pra que você pudesse ter mais clareza, não necessariamente 100% das pessoas possam... como que eu posso dizer?

**[06:02]** concordar com essa categorização ou especificamente com esses documentos, mas assim, com a minha experiência ao longo dos anos e com muitas pessoas que eu acabo conversando de grandes empresas, o que eu fiz aqui foi trazer o que na minha opinião é o que tem de mais relevante aí pra vocês quando a gente tá falando de documentação. E, obviamente, ao longo do curso a gente vai acabar esbarrando em diversos documentos, mas esses caras aí que a gente acabou vendo, né, e agora tendo uma visão um pouco mais clara de uma forma categorizada, eu acho que eles vão fazer bastante sentido, independente do momento que você vai estar na jornada ali do seu projeto. Fechou? Então é isso, galera. Espero que você tenha curtido. Tudo de bom e até a próxima.

---

← [Gerando guidelines na prática](../m07-engineering-guidelines/fc07-m07-a08-gerando-guidelines-na-pratica.md)
