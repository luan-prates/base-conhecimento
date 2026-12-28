---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domínio Categoria"
aula: 19
titulo: "Cobertura de testes"
duracao: "04:48"
status: transcrita
conteudo_id: 7674
video_id: "47d9ffd7-42d5-4a35-aaef-555441ff4637"
temas: []
---

# Cobertura de testes

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domínio Categoria](f336-m03-dominio-categoria.md)

← [Refatorando entidade categoria usando DomainValidation](../m03-dominio-categoria/f336-m03-a18-refatorando-entidade-categoria-usando.md) · [Encerramento Capítulo 2](../m03-dominio-categoria/f336-m03-a20-encerramento-capitulo-2.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Sejam muito bem-vindos, muito bem-vindos a mais uma aula. E, bom, a gente finalizou, finalizamos aqui a nossa Domain Validation, a gente fez todas as validações ali de questão de regras, para a gente reutilizar em várias entidades e raízes de agregação. Foi bem legal. A gente fez também os testes da Domain Validation, fez todos os testes, utilizou bastante das melhores práticas, dados randômicos. Fez bastante coisinha legal também. O Category também, a gente seguiu muita coisinha legal, muitas boas práticas legais. E também aqui a Domain Validation, para dar um pouco mais de legibilidade e um pouco mais fácil de entender aqui as regras, também ficou legal. Enfim, a gente finalizou esses carinhas aí. E, então, nessa aula aqui eu queria trazer para vocês uma ferramenta que eu uso para estar checando sempre o Code Coverage, a cobertura dos testes, sempre que eu estou escrevendo algo.

**[00:54]** Porque, conforme vocês já devem saber, o Visual Studio Enterprise, ele tem o Code Coverage, na empresa que eu trabalho, a gente tem ele. Porém, o Visual Studio, tanto o Visual Studio Community como o intermediário ali, que se eu não me engano é o Business, eles não têm Code Coverage. Então, pessoalmente, eu utilizo o intermediário ou o Community e eles não têm Code Coverage. E, para mim, não ficar desfalcado, porque é importante, é legal você estar vendo sempre a cobertura de testes, etc. Então, eu utilizo essa ferramenta aqui. Eu vou pegar aqui a extensão, somente para mostrar para vocês. Esse carinha aqui, o RunCoveredReportJS2022, porque eu estou usando o Visual Studio 2022. Esse carinha aqui foi feito pelo Chris Dexter, na Open Source, a comunidade contribui bastante.

**[01:41]** E é muito legal, porque eu consigo vir aqui, Tools, RunCodeCoverage, e ele vai rodar o ferramental que ele utiliza. E me dá um relatóriozinho muito massa, com todos os arquivos e como está a minha cobertura. E o legal é que também, trazendo aí já, a gente usando o TBD, a gente sempre tem 100%, porque com o TBD, eu primeiro faço o teste para depois criar um código de produção, um código de implementação, o que faz com que o código já nasça coberto. Então, 100% do código vai ser coberto mesmo seguindo o TBD. Beleza? E isso é muito massa. Esse carinha aqui é muito massa, eu consigo vir certinho, entrar aqui e ver as linhas. É, eu entrei no Exception, que não tem nada. Mas deixa eu voltar aqui.

**[02:27]** Eu consigo entrar, por exemplo, aqui, vamos ver a nossa categoria. Eu entro aqui, vejo todo o código, está tudo coberto, tudo verdinho, sempre que tem um if, também está tudo verdinho dos dois lados. Eu consigo ver aqui também, todos os branches que passou, consigo ver bastante dados aqui. Bem legal, eu gosto muito dessa ferramenta. E algo legal também dela, é que se eu rodo ela e venho aqui, e abro uma, vamos dizer que o Domain Validation, na verdade ele não aparecia, deixa eu ver se categoria aparece. Também não, deixa eu só vir aqui no Tools, Toggle Coverage. Vou rodar novamente, acho que ele não pegou.

**[03:13]** Mas quando eu rodo, vamos lá, rodou. Acho que eu tenho que manter ele aqui, deixa eu ver. Se eu abro, isso, eu acho que eu tenho que manter ele aberto. Mas se eu rodo ele e venho aqui e abro a categoria, está tudo me mostrando aqui certinho o que está coberto, o que não está. Eu consigo até desenvolver aqui, deixando esse verdinho. Aqui eu tenho o Toggle Code Coverage Highlight, e eu faço ele sumir com esse Highlight aqui. Acho que até por isso que não apareceu também, porque eu havia clicado nesse carinha antes, para ele não aparecer. Eu consigo vir aqui no Domain Validation, consigo ver todas as linhas cobertas, consigo vir aqui na entidade, aggregate. Enfim, consigo ter uma visualização certinha do que eu cobri com o teste.

**[04:01]** Porque às vezes, mesmo usando o TDD, é bom rodar esse carinha para dar um double check ali, checar novamente se está tudo testado, bonitinho. Mesmo usando o TDD, normalmente vai ser 100% de teste sempre. Mas até não usando o TDD, ou usando também, é super bom essa ferramenta, porque você consegue ter um controle de seu Code Coverage. Você consegue ver se algo faltou ser testado, você consegue ver se alguma branch do teu código não foi devidamente testada também. É muito, muito legal mesmo. Eu gosto bastante, eu utilizo sempre. E, bom, essa aula aqui era isso. Era mais para apresentar essa ferramenta que eu utilizo bastante, eu gosto bastante. Então, muitas vezes você tem que esperar uma pipeline rodar para te mostrar lá no Sonar a cobertura de teste. Você pode colocar essa ferramenta aí e já ir trabalhando e vendo a cobertura. Beleza? Espero que te ajude aí. E estamos juntos.

**[04:46]** Abração e até a próxima.

---

← [Refatorando entidade categoria usando DomainValidation](../m03-dominio-categoria/f336-m03-a18-refatorando-entidade-categoria-usando.md) · [Encerramento Capítulo 2](../m03-dominio-categoria/f336-m03-a20-encerramento-capitulo-2.md) →
