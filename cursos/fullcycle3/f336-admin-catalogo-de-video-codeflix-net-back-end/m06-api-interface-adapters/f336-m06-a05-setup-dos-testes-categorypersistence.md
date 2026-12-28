---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "API - Interface Adapters"
aula: 5
titulo: "Setup dos testes CategoryPersistence"
duracao: "10:40"
status: transcrita
conteudo_id: 7983
video_id: "b3fcfa88-a0fd-41ee-a539-6c0e8be77792"
temas: []
---

# Setup dos testes CategoryPersistence

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [API - Interface Adapters](f336-m06-api-interface-adapters.md)

← [Setup dos testes ApiClient](../m06-api-interface-adapters/f336-m06-a04-setup-dos-testes-apiclient.md) · [Criando o projeto da API](../m06-api-interface-adapters/f336-m06-a06-criando-o-projeto-da-api.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Sejam muito bem-vindos, muito bem-vindos a mais uma aula. E bom, na última aula, a gente fez um pouco do que a gente precisa. A gente fez o Custom Web Application Factory, né? Também fizemos aí o nosso API Client, ok? E bom, tem mais um carinha aí que a gente precisa, né? Se a gente voltar aqui no nosso teste, a gente precisa do nosso Persistence aqui, né? Pra olhar ali pras categorias do banco de dados e dar um GetByID buscando uma específica, né? Então, bom, vamos implementar esse carinha. Pra implementar esse carinha, a gente vai usar o seguinte. Aqui no próprio Category, a gente criou esse columns, ok? Que é onde vão ficar os comuns da categoria. A gente vai criar aqui um novo carinha, que vai ser o CategoryPersistence.

**[00:47]** CategoryPersistence, ok? Vai ser aí a parte Persistence de categorias, né? Então, eu vou fazer esse carinha public, vou tirar todos esses carinhas daqui. Ok, e a gente tem um método só, né? Que a gente até usou lá no nosso teste. Bom, a gente vai fazer somente o que a gente precisa, que é o GetByID, ok? Então, ok, ele vai ser público, né? Public, vai retornar um Task e um Category aqui. Category. Bom, na verdade, deixa eu pegar o Task aqui primeiro, né? Category, novamente, não vai aceitar. Category é MoneySpace e eu estou tentando usar como um chip. Então, eu vou dar o using aqui.

**[01:34]** DomainEntity igual a Cycle.foodflix.catalog. Ah, na verdade, aqui a gente vai precisar do nosso Domain, né? A gente vai pegar a categoria, a entidade, então vai ser Domain.Entity. Ok, então aqui a gente já tem o DomainEntity e aqui a gente fala que vai retornar o DomainEntity.Category. Perfeito. GetByID vai receber um ID, né? Que é um ID. Ok, a gente traz esse cara. E aqui eu posso já usar assim, né? E aqui, na verdade, a gente vai precisar de um Context, né? E aí vai ser um CodeFlix.Catalog.DbContext.

**[02:34]** CodeFlix.Catalog.DbContext. Ok, eu trago esse cara. E vai ser o nosso ProgramContext. Tá legal. Perfeito, então aqui pra encontrar vai ser UnderlineContext.Category.AsNoTracking, né? Pra gente não sair de qualquer quest, de qualquer tracking. AsNoTracking. Ok. Vamos puxar esse carinha lá do nosso Antiframework. Ok, aí eu coloco aqui ponto, né? E eu vou precisar achar esse carinha. Então, FirstOrderFull. Que é isso aqui. Vamos dar um Await. Marca esse carinha como assíncrono. Beleza, FirstOrderFull. X, né? Que vai ser a nossa categoria.

**[03:21]** Ponto. ID. Tem que bater com o ID que a gente passou aqui. Beleza, então é isso. Aqui a gente tá reclamando, né? Porque pode retornar NULL. Então, vamos deixar ele retornar NULL aqui. Deixa ele retornar NULL. Vou só quebrar aqui pra ficar mais legível um pouquinho. Beleza. Na verdade, eu poderia até fazer assim, né? Ok. Categories. AsNoTracking. FirstOrderFull. Beleza. Aqui eu vou criar o nosso construtor. Só pra injetar esse cara no construtor. Belezinha. Bom, por enquanto é somente esse método que a gente tá usando. E a gente vai criando conforme a gente for precisando de novos métodos. Beleza. Beleza, criamos aqui então esse carinha. Vamos ver...

**[04:08]** Se ele está de acordo. Na verdade, lá no nosso, na verdade não vai ser no Base aqui, né? Porque é uma persistência bem referente à categoria. Então vai ser aqui no próprio column. Vou vir aqui. E vou acabar criando esse carinha aqui, né? Na verdade, CategoryBaseFixer. Esse carinha eu vou colocar aqui. Vai ser public mesmo, que eu posso usar nos testes, né? Public. Category. Persistence. Eu vou chamar de persistence. Ok? E no nosso construtor. Eu vou, na verdade aqui, chamar o Base, né? Meu Base, beleza.

**[04:54]** E fazer o nosso persistence. Vai ser igual a new. CategoryPersistence. E aqui eu passo o GetContext. Get... GetDBContext, como a gente colocou mesmo. Só pegar aqui na fixer. O nosso CreateDBContext. Na verdade, a gente cria o DBContext. CreateDBContext. Ok. Então aqui eu tenho um novo, né? Criando o contexto ali no nosso banco de dados. Perfeito. E aí a persistência a gente já vai ter. Então, aqui no teste, já é para ele não estar mais dando erro, né? Ele está reclamando aqui que pode ser new.

**[05:42]** Ah, na verdade, converting new. Literal or possible new value to non-null type. Na verdade, eu vou colocar um var aqui, só para... Var, beleza. Aí ele já resolve. E aqui eu com exclamação, porque se passou, é porque não era new, né? Então, perfeito. Aqui eu já estou buscando pelo ID. Então, pelo menos, o que a gente precisava aqui, a gente já fez. Porém, aqui, alguns pontos, né? Aqui no nosso Common Category, aqui, a gente fez o persistence, belezinha. A gente veio aqui e colocou, né? Ao iniciar, já cria esse cara. Porém, a gente tem que fazer isso aqui também no nosso BaseFixer, né? Que a gente acabou usando aqui o nosso API Client, a gente colocou aqui. Mas, aqui, a gente só instanciou o faker, né? Esse cara não vai ter nada quando chamar lá. Então, vamos trocar esse carinha aqui por um método que tenha corpo.

**[06:30]** Ok. Então, aqui o faker é o faker mesmo. Mas, aqui, a gente vai ter outros carinhas também. Um desses carinhas vai ser o nosso Custom Web Application Factory. Vamos lá. Custom Web Application Factory. E vai ser o nosso Web App Factory. Ok. Está aí falando aqui. Using the generic type, Ah, na verdade, eu não passei, né? Esse cara aqui, por enquanto, na verdade, eu vou ter que pegar o Program. Mas, por enquanto, ele vai dar erro aqui. Vamos deixar ele dando erro. Na verdade, eu vou só, depois a gente muda, colocar um BaseFixer aqui. Isso, com certeza, vai dar erro.

**[07:18]** Mas, a gente deixa esse BaseFixer aqui só pra, mais pra frente, a gente colocar certinho aqui o Program. Ou melhor, vamos por o Program, né? Porque, aí, bom que ele já fica usando de erro aqui. Aí, a gente não tem surpresas aí pra frente. Então, beleza? Vou chamar de Web Factory mesmo. Web App Factory. Ah, e eu vou também criar um novo carinha, que vai ser o o nosso HTTP Client. HTTP Client. Esse cara não tem generic. E eu vou chamar ele de HTTP Client mesmo. Vai ser público também. Ok? Caso a gente precise em algum lugar. Ok. Então, eu vou ter esses três caras. Aqui, logo após o faker, eu vou chamar o nosso Web App Factory.

**[08:03]** Vai ser, agora, new esse carinha aqui. Beleza. O Program ainda não existe. Ok. Uma vez que eu tenho ele, o nosso HTTP Client vai ser, não, na verdade, esse cara. Vai ser o nosso Web App Factory ponto Create Client. Isso. Porque eu já vou criar um Client configurado pra bater no nosso software, no nosso Web API que está rodando em memória. Beleza? Uma vez que eu tenho o nosso HTTP Client, eu posso criar o nosso API Client. Vai ser igual um novo API Client que recebe o nosso HTTP Client. HTTP Client. Porque ali, se eu for lá, a gente acabou recebendo um HTTP Client, que é o que ele vai usar.

**[08:50]** Então, perfeito. Aqui o único erro é o esse Program, que ainda está dando erro, mas na próxima aula a gente já vai partir pra implementar de fato ali o nosso a nossa API o nosso projeto de API e aí a gente já vai ter o Program e aí a parte dos testes aqui, pelo menos, a configuração dos testes e implementação dos testes, vai estar ok. Aí a gente só parte pra implementar a nossa API e testar ela. Beleza? Bom, então até o momento tudo certinho. Eu vou rodar um build aqui só pra garantir. O único erro que tem que dar é o nosso Program. Enquanto isso vamos lá no nosso teste. Aqui já parou de dar os erros. Tá tudo belezinha. Ok. Deu o Program. O Program não existe. É isso aí. Perfeito, então. Até aqui tudo certo. Eu não consigo nem rodar os testes porque ainda não tem nada, mas já está aqui o nosso teste da API.

**[09:39]** É um end-to-end API. Belezinha. Na verdade, deixa eu só pegar aqui o teste pra ver se... Beleza, não buildou. Deixa eu só voltar aqui no teste pra gente ordenar certinho aqui. Ele está primeiro por Project e depois por Crate. É, isso está ok. Por que será que ele abriu esse cara aqui? Crate Category, Crate Category. Ah, tá o Display Name. Eu deixei em branco. Mas ainda assim não era para ele ter ficado daquele jeito, né? Mas vamos lá. Esse cara aqui, na verdade, é Name of Crate Category. Vamos ver aqui. Ah, boa. Agora o nome ficou bonitinho. E perfeito. Na próxima aula a gente parte pra de fato implementar a nossa API. Beleza? E aí a gente começa a seguir no TDD. A gente já tem aqui a estrutura básica dos testes e a gente vai... Ah, manda o tal, tem que retornar tal, manda o tal payload, tem que retornar isso.

**[10:31]** E aí a gente já vai testando a API de fato. Está bem legal. Beleza? Bom, muito obrigado por estar comigo até aqui nessa aula e até a próxima aula, hein? Abração.

---

← [Setup dos testes ApiClient](../m06-api-interface-adapters/f336-m06-a04-setup-dos-testes-apiclient.md) · [Criando o projeto da API](../m06-api-interface-adapters/f336-m06-a06-criando-o-projeto-da-api.md) →
