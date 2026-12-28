---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "TDD - Test Driven Development"
modulo: "Testando outras camadas"
aula: 8
titulo: "Preparando estrutura de mocks"
duracao: "14:00"
status: transcrita
conteudo_id: 15016
video_id: "4851f133-e4a7-4360-ab6d-3bdfcf8ddb4a"
temas: []
---

# Preparando estrutura de mocks

[Full Cycle 4.0](../../00-full-cycle-4.md) › [TDD - Test Driven Development](../f410-tdd-test-driven-development.md) › [Testando outras camadas](f410-m04-testando-outras-camadas.md)

← [Preparando teste para criação de booking](../m04-testando-outras-camadas/f410-m04-a07-preparando-teste-para-criacao-de-booking.md) · [Controlando comportamento dos mocks](../m04-testando-outras-camadas/f410-m04-a09-controlando-comportamento-dos-mocks.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora que eu já tenho essa ideia principal, existem algumas coisas rápidas que eu consigo fazer. Por exemplo, o Fake Booking Repository, que é o que a gente já estava trabalhando antes. Então, vamos lá. Primeira coisa que eu vou, eu vou lá na minha camada de domínio, onde eu tenho meus contratos de repositório, e eu vou colocar aqui, então, o meu BookingRepository.ts. Esse meu BookingRepository.ts é uma interface, né? Então, eu vou colocar aqui, ó. Export, Interface, BookingRepository. Vamos ver se o Copilot me ajuda. Eu vou ter que ter um save, que é um booking aqui para mim, e aqui não é um DTL, vai ser o booking mesmo, que eu preciso ter.

**[00:52]** E eu vou ter o findById, que é uma string retornando o booking ou nu. Certo? Então, não muda nada do que a gente já tinha feito. E agora, aqui embaixo, eu vou implementar o meu repositório. Eu vou colocar fakebookingrepository.test. Beleza? Esse é o meu fakebookingrepository. Fakebookingrepository, o lance vai funcionar da seguinte forma. Eu vou dar um export class fakebooking repository implement o nosso booking o nosso booking repository aqui para mim.

**[01:44]** E esse cara vai me forçar a implementar algumas coisas aqui. Vamos ver se ele vai me ajudar. Deixa eu importar aqui. Então, vamos lá. Eu tenho os meus bookings, que nem a gente fez até agora. Aí eu tenho o save e eu tenho o find by ID. O find by ID pra mim tá claro. Mas o saving dessa história talvez ele seja um pouquinho diferente find by id. Find by id pra mim tá claro. Mas o saving dessa história, talvez ele seja um pouquinho diferente. Vamos lá. Eu quero buscar o id, ele vai retornar o id. Cara, eu acho que não tem muito segredo. Eu acho que é isso mesmo que a gente pode trabalhar. Se não der, ou se ele retornar um outro valor, se ele não encontrar a gente retorna o mesmo, vou deixar assim por enquanto e daí a gente vê como é que a gente acaba trabalhando aqui, tá?

**[02:36]** Então vamos lá galera, o lance é o seguinte agora que eu tenho esses caras aqui, né, então esse cara aqui já está resolvido, que é o meu fakebooking repository. Import. Fakebooking repository. Esse cara aqui já está aqui, ó. Fakebooking repository. Que vai ser esse cara. Então vamos lá. Então voltando à ideia principal do que a gente estava fazendo antes, nós estávamos aqui em cima, né, criando algumas variáveis, definindo algumas variáveis. Uma era aqui, let, que é o nosso fake booking repository, que é esse cara aqui, que a gente vai trabalhar.

**[03:26]** Depois disso, a gente tem o before it, que é o que a gente já estava acostumado, onde ele cria um new fake booking repository. Beleza? Agora, o que acontece? A gente precisa também ter o nosso booking service. Então, vamos criar o nosso Booking Service por hora aqui também. Então, vamos lá, Services, New File, BookingService.ts. E nesse meu BookingService.ts, ele é o cara que, de forma geral, ele acaba sendo o mais longo, o mais complicadinho, que não é muito complexo também, né? Eu vou colocar aqui booking, service, aqui para mim.

**[04:13]** No construtor desse cara, esse cara, ele é um pouco diferente. Concordam comigo? Porque ele precisa tanto da property, do user e do booking, a repository aqui para mim. O construtor dele é um pouco diferente. Conseguem concordar comigo? Esse cara é um pouco diferente. Depois disso, a gente vai precisar que ele tenha um método chamado de createBooking. Então, eu já vou criar esse método aqui pra mim por enquanto. Um async createBooking, onde eu sei que eu vou receber um DTO, certo? Que vai ser o meu createBookingDTO.

**[05:00]** Legal? E eu vou retornar nesse cara uma promise de booking aqui para mim. Legal? Então é basicamente isso que eu preciso nesse momento, é isso? Eu tenho um Create Booking de Tio, ele retorna aqui uma promise desse cara aqui pra mim, tá? Fora isso, galera, é isso que eu preciso desse cara por hora, tá? Por que por hora? Wesley, você não tem que fazer o teste antes? Sim, a gente precisa fazer o teste antes. Mas pra eu fazer esse teste, eu Sim. A gente precisa fazer o teste antes. Mas pra eu fazer esse teste, eu preciso manipular algumas coisas. Como eu disse pra vocês, pra eu fazer esse cara funcionar, eu preciso consultar o property ID pra eu pegar esse objeto, eu preciso pegar o meu guest ID que vai ser o meu user ID, que eu preciso pegar esse meu objeto também.

**[06:04]** E eu preciso garantir o comportamento desses objetos, porque senão a coisa vai dar ruim. Então, o que eu vou fazer agora aqui, que eu quero que você preste muita, mas muita atenção? O que eu vou fazer aqui, pessoal, é o seguinte. Eu vou, tá? Aqui no meu teste, eu vou criar algo que eu vou chamar de obviamente let bookingService que vai ser o meu bookingService que eu acabei de criar, né, no final das contas é isso então vamos lá, o import bookingService que eu acabei de criar. Tem o cara, o fake booking repository que eu não sei porque ele tá bravo aqui comigo até agora.

**[06:55]** Será que eu chamei esse cara de outro nome? Infrastructure. Deixa eu olhar aqui. Fake booking repository. Fake booking... Ah, o F maiúsculo. Fake booking repository aqui pra mim. Agora esse cara resolveu. Certo? Então eu preciso do fake booking repository. Mas eu preciso do service da minha property e eu preciso do service da minha property e eu preciso do service do meu user. A questão toda agora está aí. Então, o que eu vou fazer? Eu vou criar algo que eu vou chamar de mock property service.

**[07:43]** Legal? E esse mock property service, qual é o objetivo dele? É eu poder controlar o resultado que esse cara vai me retornar. Controlar resultado por resultado, parâmetro por parâmetro. Então, nesse caso aqui, esse mock, eu vou usar um recurso do Jest. Cada linguagem de programação tem a sua forma de fazer, tá? Mas eu vou colocar aqui jest.mocked, tá? E aqui eu vou passar, nesse meu caso, o meu property service aqui para mim. E aqui o user service eu vou fazer na mesma coisa aqui, tá? Então é basicamente isso que eu vou acabar fazendo aqui nesse caso, tá? Então é basicamente isso que eu vou acabar fazendo aqui nesse caso, tá? Então eu vou ter o just mocked property service e eu vou obviamente precisar importar o property service aqui. Então eu tenho o property service e o meu user service.

**[08:39]** Wesley, pra que que serve esse mock? Como que esse cara ele vai me ajudar? Esses caras aqui, o que que eles vão retornar no final da história, quando a gente precisar? Uma nova property e um user service baseado na busca que a gente fizer. Então, esse aí é um ponto importante. Para o meu Jest saber com quem eu estou falando aqui no meio dessa história, eu já vou marcar aqui que esses caras vão ser mockados. Eu vou falar jest.mock e eu vou colocar aqui, ó, ponto barra property service e a mesma coisa com o meu user service. Então, o que que acontece aqui, galera? Esses caras, eles vão ser manipulados o tempo inteiro pra gente ter o resultado que a gente quer. Então, uma vez que a gente tem isso, o que eu vou fazer aqui no final das contas? No meu before it, eu vou fazer aqui, ó.

**[09:33]** const mock property repository é igual a asn, e aqui o meu user repository é igual a asn também. Por que eu estou fazendo isso? Porque para mim aqui, tanto faz o repositório que eu vou colocar dentro desse cara. Estou nem aí. Por quê? Porque eu não vou usar esse repositório. Eu preciso desses caras pra eu poder passar como uma dependência, tá? O que que isso significa? Significa que eu vou fazer o seguinte. Lembra que eu tenho aqui o meu mock property service? Eu vou fazer simplesmente assim com ele.

**[10:22]** mock property service é igual a new property vou fazer simplesmente assim com ele. mock property service é igual a new property pro property service tá? Mas, nesse meu property service, o que que eu recebo aqui dentro? no final das contas eu preciso de um repositório então eu vou colocar aqui ó mock property repository legal? mas fora isso o que que eu vou dizer aqui pra ele? que esse cara é um mock do jest ou seja, eu quero poder manipular, esse cara aqui pra mim é falso. Eu quero manipular todos os resultados dos métodos que ele traz pra mim.

**[11:09]** Então eu vou colocar assim, ó. AsJest.Mocked E aqui eu vou passar o meu Property Service. Então eu tô dizendo aqui agora que esse cara é um mock. Eu tô falando aqui que eu vou poder manipular os dados desse cara. Como assim manipular o Wesley? Eu já vou mostrar aqui pra vocês. Eu vou fazer a mesma coisa com o user service agora, tá? O user service vai ficar new user. User service receber um repositório vazio, tanto faz. Por que tanto faz? Porque eu vou manipular o resultado desse cara de qualquer forma. O que eu precisava é ter um parâmetro pra conseguir passar aqui dentro. Por isso que eu falei que o meu repositório é N pra eu poder passar qualquer dado. Tá? Agora que eu tenho esses caras aqui, eu tenho também o meu fakebooking repository aqui pra mim, certo? Então eu tenho esse meu cara aqui, ó.

**[12:09]** Eu tenho meu fake booking repository, e agora que eu tenho esse cara aqui, agora chegou a hora de eu definir o meu service, certo? Como que eu vou definir o meu service? Agora a coisa ficou mais fácil, né? Eu vou fazer o seguinte, eu vou ter o meu booking service ele vai ser igual a new booking service e agora esse cara aqui eu vou ter que passar um construtor pra ele, no meu construtor ele vai precisar receber o fake booking repository opa, quer dizer, é o fake booking repository ele vai precisar receber o nosso mock property service e o nosso mock user service aqui para mim. E o porquê que eu estou colocando esses caras aqui?

**[12:56]** Porque o meu booking service, o que ele vai precisar fazer? Ele vai ter que buscar o meu user, ele vai ter que buscar o meu service, o meu property, e ele vai ter que buscar o meu user, ele vai ter que buscar o meu service, o meu property, e ele vai ter que buscar o meu booking, o meu repositório, para ele conseguir rodar a minha operação. Então, o meu booking service, se você perceber, ele tem três dependências. Ele tem o repositório do próprio booking service, ele tem o nosso service do property e ele tem o User Service também, tá? O que eu estou fazendo é que eu estou passando essas dependências para esse cara aqui, mas de uma forma totalmente manipulável, para que eu consiga manipular o resultado dessas dependências para eu testar apenas o Booking Service.

**[13:47]** Agora você deve estar falando, Wesley, você me complicou inteiro. Eu não entendi nada do que você falou. Então, no próximo vídeo, a gente vai deixar isso mais tangível para você entender. Fechou? Vamos nessa.

---

← [Preparando teste para criação de booking](../m04-testando-outras-camadas/f410-m04-a07-preparando-teste-para-criacao-de-booking.md) · [Controlando comportamento dos mocks](../m04-testando-outras-camadas/f410-m04-a09-controlando-comportamento-dos-mocks.md) →
