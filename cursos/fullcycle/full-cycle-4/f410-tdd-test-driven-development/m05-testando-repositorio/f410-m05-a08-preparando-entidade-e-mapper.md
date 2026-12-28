---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "TDD - Test Driven Development"
modulo: "Testando repositório"
aula: 8
titulo: "Preparando Entidade e Mapper"
duracao: "14:42"
status: transcrita
conteudo_id: 15083
video_id: "978f46c3-f2e6-4bac-96e7-425c1ff9cfe2"
temas: []
---

# Preparando Entidade e Mapper

[Full Cycle 4.0](../../00-full-cycle-4.md) › [TDD - Test Driven Development](../f410-tdd-test-driven-development.md) › [Testando repositório](f410-m05-testando-repositorio.md)

← [Criando testes de BookingRepository](../m05-testando-repositorio/f410-m05-a07-criando-testes-de-bookingrepository.md) · [Implementando BookingRepository](../m05-testando-repositorio/f410-m05-a09-implementando-bookingrepository.md) →

## Transcrição

**[00:00]** Bom, pessoal, no vídeo anterior a gente criou esse teste, obviamente ele não está passando, porque a gente não tem o Booking Entity e a gente não tem o TypeURM Booking Repository aqui para a gente. A gente já sabe como é que essa parada funciona, então vamos criar, basicamente não muda muita coisa do que a gente já tinha feito. Então a gente vai aqui no nosso Booking Entity. Então vamos lá. BookingEntity.ts E nesse BookingEntity.ts, a gente vai criar as classes que a gente precisa. Então, a classe que a gente precisa. Export Class Booking entity Aqui a gente vai ter que mapear, né?

**[00:53]** Arroba entity Aqui pra mim que é bookings, eu nem preciso colocar name aqui, ele já vai entender se eu colocar dessa forma Bookings E aqui a gente vai então Primary column se eu colocar dessa forma, bookings, e aqui a gente vai então, primary column, eu vou usar uuid, e daí aqui a gente vai ter então o nosso id, que é uma string. Agora, o que que acontece? acontece, eu tenho as outras colunas que eu tenho que colocar que é a column de date time, né, então aqui eu vou ter que colocar type date time e o name dela é start date e aí e o name dela é startDate e aí o nome dela é startDate dessa forma aí depois disso eu tenho o endDate, vamos ver se ele já me ajuda aqui com o meu endDate depois disso eu tenho o guest count então vamos aqui ó, o type desse cara eu nem preciso de type que ele já vai saber qual que é mas aqui é um guest count beleza e agora que eu tenho um guest count, um guest count aqui que é do tipo number aí eu tenho um guest count um guest count aqui que é do tipo number aí eu tenho o total price então vamos lá aqui

**[02:35]** total price que o type é decimal e eu não sei nem porque ele não tá alinhando esse cara aqui pra mim foi porque faltou esse cara do decimal e depois disso eu tenho o status, né status o status né status que eu nem precisava na realidade do nome dele porque o nome dele é óbvio, então eu vou deixar até colar um aqui vazio que é o nosso status mas aqui eu vou colocar somente dois tipos tipos, confirmed ou cancelled.

**[03:31]** Vou ter que importar esse cara aqui do type ORM. Maravilha, fiz as minhas importações. Mas agora a coisa não é tão simples, porque a gente tem diversas relações. Quais são as relações? Eu posso ter uma relação de muitos bookings para uma única propriedade, certo? Ou seja, eu posso ter vários agendamentos para uma única propriedade. Então aqui eu vou fazer um outro mapeamento many to one nesse caso e o many to one, vamos ver se ele me ajuda aqui, ele vai precisar de uma property entity que eu vou importar que vai ser a minha property mapeando pro property bookings aqui pra mim e pode ser que, inclusive, esse cara seja nulo.

**[04:32]** Nulable. Ah, ele não pode ser quando ele tem esse cara aqui, quando ele precisa ter esse cara aqui. Certo? Então, ele tem aqui property.bookings aqui pra mim. Agora, por que ele tá dando erro aqui no meu property.bookings? A gente já vai ver, mas eu vou botar aqui um join column aqui para mim. Então, arroba join, column, chamado de property ID, que a property vai ser property entity, tá? Ou seja, essas são as colunas, né? Que ele usa pra fazer esse relacionamento. Agora, por que ele não tá achando esse bookings? Porque lá no nosso property entity, a gente tem que fazer essa relação aqui também, ó.

**[05:21]** Meu property entity, eu... Lá que eu tenho many to, aqui eu tenho many to one, no property entity eu tenho o one to many, né? Então aqui eu vou colocar, ó, one to many pro meu book entity, onde ele tem o booking, que é o booking property que a gente tem aqui, e o nome desse cara chama bookings, né? E pode ser uma lista de entidades de booking. Então, isso pra gente aqui é importantíssimo pra gente conseguir fazer o mapeamento. Então, uma propriedade pode ter diversos bookings, tá? Por isso que eu tenho uma lista de bookings aqui. E um booking pode ter várias propriedades.

**[06:09]** Então é basicamente isso. Pode ver que agora funcionou esse nosso mapeamento. A outra coisa que eu vou fazer, aqui já para a gente, é o nosso mapper. Então eu vou chamar esse cara de bookingmapper.ts. de bookingmapper.ts e esse nosso bookmapper ele já é mais chato, né? não digo chato, é que ele é maior, né? ele tem bastante coisa, então eu vou colocar export class bookingmapper e agora vamos lá, static to domain recebendo a nossa entidade, que é do tipo booking entity aqui para mim. E ele também pode receber uma property ou não, né?

**[06:58]** Property, que é do tipo property. que é do tipo property. E ele vai retornar para a gente um booking de verdade, né? Ou seja, um booking de uma entidade de verdade. Quando eu digo entidade de verdade, é uma entidade do core domain aqui para a gente. E o property, mesma coisa aqui pra mim né maravilha e o booking mesmo esquema a única coisa aqui que eu não tô gostando é que eu vou chamar bom, isso aqui tá certo o que que tá errado? ah, espera um pouquinho o que que eu tô fazendo de errado com a sintaxe?

**[07:58]** aparentemente esse cara tá certo por que que ele não pode retornar booking? ele recebe um booking entity tem uma property que ele pode retornar booking? Ele recebe um booking entity, tem uma property que ele pode retornar e ele retorna um booking. Ah, é porque eu não estou retornando nenhum booking ainda. Então, vamos lá. Então, a primeira coisa que eu preciso é ter o nosso guest para eu falar quem vai ser o nosso guest da casa, né? Que está no booking. Então, eu vou colocar const guest é igual a user mapper ponto to domain entity guest por isso que foi importante, galera a gente fazer esse tipo de coisa aqui pra gente tá, porque senão ia começar a dar um um baita trabalho ali pra gente, na hora de fazer esses mapeamentos, ele tá dando erro ainda porque senão ia começar a dar um baita trabalho ali para a gente na hora de fazer esses mapeamentos.

**[08:47]** Ele está dando erro ainda, mas a gente já ajusta esses tipos de cara aqui. Aí eu preciso do data, o date range também. const date range é igual a new date range. E aqui eu tenho o entity start date e o end date aqui pra mim legal? agora que eu tenho isso eu tenho que montar meu booking, const booking é igual a new booking e agora no meu booking aqui, vamos ver ele vai ter o entity .id ele vai ter o nosso property aqui, ou ele pode, se ele não tiver a property inteira, eu tenho o meu property mapper, que é entity property aqui.

**[09:38]** Provavelmente a gente vai ter que fazer uma implementação lá no nosso property mapper também. Aí eu tenho o meu guest, eu tenho meu date range e eu tenho o entity guest count aqui que ele precisa aqui também pra gente trabalhar. Deixa eu importar esse meu property mapper aqui pra mim. E a única coisa aqui que ele tá bravo por enquanto comigo é esse user mapper to domain entity.guest. E o entity.guest, ele está entrando aonde? Esse guest é para ser um usuário, na realidade, né? Bom, a gente já olha esse cara aqui galera, eu acho que é alguma coisa de importação inclusive errada agora que eu já tenho esse cara eu vou fazer assim ó, booking e eu vou forçar agora aqui ó, total price é igual ao number de entity total price.

**[10:45]** E o status é o status. E aqui eu retorno o booking aqui pra mim. Bacana? Então, tá feito. Só tem que olhar esse guest aqui, porque que ele tá... Property guest não existe em booking entity. Será que eu esqueci de colocar Booking Entity? Será que eu não coloquei o Guest? Era pra eu ter colocado... Cara, não coloquei e o Guest tem relação, né? Obviamente. Então, vamos lá. Vamos colocar o Guest. O Guest é o mesmo tem relação, né? Obviamente. Então, vamos lá. Vamos colocar o guest. O guest é o mesmo esquema, tá? É many to one. Então, vamos lá. Many to one onde eu tenho user entity que eu tenho que importar que é um user certo? basicamente isso e eu não preciso de mais nada aqui, basicamente é isso e daí logo embaixo eu vou dar um join column com meu guest id e vou falar que ele é um guest de user entity, agora sim eu posso falar, eu posso ter ali dentro do meu booking vários guests e esses caras aí são separados por guest id, tá, e o guest id é um tipo de user aqui pra mim, beleza?

**[12:21]** então agora o meu mapper em tese ele deve tá ok e por último aqui o meu mapper em tese ele deve tá ok e por último, aqui no meu mapper, eu preciso fazer to persistence ou seja, aqui eu recebo uma entidade do type rm e transformo ele numa entidade de domínio agora eu recebo um domínio e retorno no formato do type rm então aqui eu vou dar um esse aqui é mais fácil, to persistence, ele recebe um entity, uma entidade de verdade, e retorna uma entidade do type urm. Vamos ver se ele já preencheu automático aqui para mim bem. Então, booking entity, get id, o property, property mapper, to persistence, domain, get property, aí o guest, user mapper, to persistence, aqui domain, ponto get guest, e eu não tenho um get guest no meu domain, por que que eu não tenho get guest?

**[13:30]** Aqui no meu domínio eu não tenho get guest? Get guest, get guest Galera, eu não tenho um get guest no meu domínio Olha só Get guest Return Galera, eu não tenho um get guest no meu domain. Olha só. Get guest. Return. Aqui para mim, galera. Olha só. Cadê o meu mapper aqui? Get guest. Daí eu tenho start date, end date, guest count, total price e status, que é domain.getStatus aqui para mim.

**[14:19]** E o total price é getTotalPrice também, domain.getTotalPrice Beleza? Então eu tenho id, property, guest, startDate, endDate, guestCount, TotalPrice, status, e eu retorno a minha entidade. Próximo vídeo a gente continua, galera, que a gente acabou de fazer um mapper e a nossa entidade. Vamos nessa!

---

← [Criando testes de BookingRepository](../m05-testando-repositorio/f410-m05-a07-criando-testes-de-bookingrepository.md) · [Implementando BookingRepository](../m05-testando-repositorio/f410-m05-a09-implementando-bookingrepository.md) →
