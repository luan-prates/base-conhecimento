---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Caso de uso listagem de categorias"
aula: 1
titulo: "Definir caso de uso para listar todas as categorias com TDD"
duracao: "09:34"
status: transcrita
conteudo_id: 10967
video_id: "82799e89-3613-412a-b086-a3be479926a9"
temas: []
---

# Definir caso de uso para listar todas as categorias com TDD

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Caso de uso listagem de categorias](f339-m07-caso-de-uso-listagem-de-categorias.md)

← [Mockery close](../m06-category-application/f339-m06-a10-mockery-close.md) · [Forcando o pattern dto com TDD](../m07-caso-de-uso-listagem-de-categorias/f339-m07-a02-forcando-o-pattern-dto-com-tdd.md) →

## Transcrição

**[00:00]** Continuando aqui, o que a gente tem que fazer agora? Justamente criar o nosso próximo use case, que é o que vai listar todos os dados. Mas agora entra um ponto bem importante, que é o seguinte. Aquele use case, pensando exatamente naquele repositório que a gente criou, que é a interface do repositório no domínio, que diz exatamente como tem que retornar os dados daquele agregado, tem uma curiosidade interessante. Vou abri-lo aqui só pra a gente entender a dinâmica, que é importante. Esse aqui. Abra aqui a nossa categoria, temos aqui o nosso domínio, o repositório e tem aqui. Beleza, então agora a gente vai usar o use case pra lidar com essa parte do nosso domínio. E aí tranquilo. Aqui eu defini que eu vou retornar um array, e eu deixei na documentação que tem que ser um array de categoria.

**[00:45]** Eu até poderia fazer um teste aqui nos nossos testes de unidade, nosso teste unitário aqui, eu poderia fazer um teste pra garantir que eu ia estar retornando isso. Mas, como a gente trabalha apenas com dados mockados, por mais que eu faça esse teste, ele vai sempre dar certo. Porque ele vai testar aquilo que eu mesmo retornei. Mesmo que eu trabalhe com outro partner de teste, me retorne um faker, um dummy, um próprio stub. Mesmo que eu trabalhe com um tipo de retorno específico, não seja um mock, não vai dar certo. Então como que a gente testa depois que realmente o repositório, ou seja, quem realmente implementou esse cara aqui, essa interface, realmente aqui no metafindall está retornando um array de categorias. Aí é no teste de integração, que não é o que a gente tem que se preocupar agora.

**[01:33]** Então agora a gente simplesmente pode retornar um array vazio, tanto faz, ou um array com categorias, e simplesmente com isso eu já consigo então fazer o nosso teste, que é o que a gente tem que fazer agora. Porque como eu disse, se eu retorno um array de categorias e faço um teste para verificar se cada item desse aí realmente é uma categoria, é um objeto da nossa entidade categoria, não estaria certo porque sempre vai passar, porque vai retornar aquilo que eu moquei, ou aquilo que eu utilizei um stub, enfim. Então feita essa consideração, vamos criar aqui o nosso teste. Deixa eu recolher aqui para ficar mais fácil. Então o nosso teste vai ficar dentro de Tests, Unity, dentro de Core, Categoria, dentro de Application, que é o que a gente vai fazer agora. Aqui dentro de Application a gente vai ter uma estrutura, UseCase. Então dentro de UseCase eu vou criar um novo teste aqui.

**[02:20]** A gente tem o GetCategoryUseCase de UnityTest, agora vamos criar um outro para reparar todas as categorias, para chamar de FindAllCategories, ou FindCategories, tanto faz. UseCase.UnityTest.PHP. Poderia até copiar desse outro aqui para facilitar para a gente, eu vou deixar ele aberto aqui do lado para copiar uma coisa ou outra, como por exemplo, Namespace não preciso, é meio que fácil automático por conta do PHPUnit. Então com o teste fica muito mais fácil. Beleza, então criamos a nossa classe. Vamos sair aqui o nosso teste. E a gente vai colocar o nome do teste só para ter algo aqui.

**[03:07]** UnityTest, perfeito. Vou deixar um nome semelhante, UnityTest.GetCategories, no plural. Agora a gente passa a nossa Closer. E vamos fazer o que precisa ser feito. Primeira coisa, vamos definir o nosso UseCase. UseCase recebe new, nosso UseCase vai ter esse mesmo nome aqui. Com exceção que não vai ter o UnityTest, então FindCategory. UseCase, ó, faltou um UseCase. UnityTest. Perfeito. Vou definir um Namespace para esse nosso UseCase.

**[03:55]** Deixa eu definir um Namespace para ele. Ele vai ficar dentro de FindUse, ele vai estar dentro de Core. Até agora. Dentro de Application. Dentro de UseCase. Com este nome. Beleza. Então essa roda teste aqui, obviamente, vai falhar. Pega PRTampTest. ComposerTest. Falhou. E realmente tem que falhar mesmo, porque não encontrou esse cara. Então vamos criar ele para passar. Vamos criar ele exatamente neste Namespace. Vem aqui, dentro de categoria, Application, UseCase.

**[04:45]** E a gente cria aqui o nosso UseCase. O Namespace dele já passou de acordo com o meu teste. Então Namespace vai ser este daqui. E o nome da class é exatamente o nome que a gente definiu aqui também. De acordo aqui, se o teste for errado, aqui vai dar erro também. Deixa eu só deixar o Master aqui, só para não dar nenhum erro. Certo. Vem aqui. Backtrue. Subi. Roda aqui.

**[05:34]** Beleza, passou bonitinho. O nosso teste já está ok. Então aquilo está indo. A próxima coisa que a gente precisa aqui é definir no nosso teste exatamente a dinâmica para ter toda aquela injeção de dependência. Eu vou falar aqui que no construtor deste cara daqui, do nosso Find, Categories, UseCase, vamos chamar de FindAll, tanto faz, ou GetCategories, tanto faz. Estou recebendo o construtor dele. Ou seja, eu vou passar no construtor, porque vocês estão parando lá chamado Depositor. E vai ser justamente o MockDepositor. Então a gente tem que criar esse cara. Então nós temos que criar um MockDepositor, para não criar um objeto do repositório que nem existe ainda.

**[06:19]** É um ponto importante que a gente trabalha dessa forma. Vamos criar aqui esse MockDepositor. A gente já tem esse Mock aqui, nesse outro. Posso até pegar ele aqui para adiantar para a gente. Criar o MockDepositor. É o mesmo processo, posso copiar aqui tudo. Então criamos um MockDepositor, utilizando aqui o sdclass, que a gente nem sabe qual classe vai implementar essa interface, que simplesmente implementa a nossa interface. Tem que importar essa interface aqui, deixa eu importar ela. Vou pegar aqui a interface, para não dar erro. Vamos pegar a nossa interface. Aqui eu estou utilizando o Mockery, tem que dar use nele também. UseMockery.

**[07:05]** Beleza, agora a gente deu o metafindAll, esse repositório tem o metafindAll, então eu vou Mocker este método. Eu vou trabalhar com o space, ou seja, para verificar se realmente eu amo esse cara. Por enquanto eu vou deixar essa parte aqui sem nada, dessa forma. Quando eu cacer, eu deixo apenas o nosso metafindAll. Só isso aqui por enquanto. Nenhum return, por enquanto eu não vou precisar trabalhar com isso não. Beleza, então nós temos o nosso repositório. E aqui eu passei ele para o nosso findCategoryUseCase. Se eu rodar, obviamente vai faltar, vai falhar porque no nosso useCase não tem esse parâmetro. A gente não injetou isso lá. Falhou. Beleza, então agora a gente vai lá fazer a suplementação para passar pelo nosso teste. Vamos ver aqui agora. Criar um novo constructor.

**[07:53]** O nome do parâmetro que eu defini lá é justamente repositor. Vou deixar esse cara como protected. E ele é do tipo, ou seja, ele é do tipo Category Repositor Interface chamado repositor. É bem importante seguir esse nome aqui porque se eu coloquei repositor 2 ou categoria repositor vai dar erro porque o nosso teste ele quer que esse parâmetro tenha esse nome aqui. Fiz a implementação, roda aqui de novo, tem que passar. Passou. Maravilha. Então a gente está sendo aí que bem arrisca o que o TDD manda. Beleza? A próxima coisa que eu já posso fazer aqui, por enquanto só para continuar a nossa dinâmica, tem que ter um método chamado execute.

**[08:44]** Se eu rodo isso aqui vai falhar. Agora eu venho aqui no nosso use case e crio o nosso método execute. Roda de novo. Passou. Perceba que a gente ainda não definiu o que eu tenho que passar de input no nosso use case, eu tinha que retornar e simplesmente está fazendo aqui bem baby steps todos os nossos procedimentos de TDD para seguir bem a risca aqui tudo o que tem que fazer, ou seja, o comportamento em si do nosso use case. Então é isso e na próxima aula a gente continua definindo o que vai ter de input, de entrada nesse nosso use case. Trabalhando novamente com o partner de TO e também de output. Então é isso aí e bora para a nossa próxima aula.

---

← [Mockery close](../m06-category-application/f339-m06-a10-mockery-close.md) · [Forcando o pattern dto com TDD](../m07-caso-de-uso-listagem-de-categorias/f339-m07-a02-forcando-o-pattern-dto-com-tdd.md) →
