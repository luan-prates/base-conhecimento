---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "TDD - Test Driven Development"
modulo: "Testando outras camadas"
aula: 9
titulo: "Controlando comportamento dos mocks"
duracao: "06:47"
status: transcrita
conteudo_id: 15017
video_id: "3b102c6d-2e5f-4675-ba25-450ae66c95c3"
temas: []
---

# Controlando comportamento dos mocks

[Full Cycle 4.0](../../00-full-cycle-4.md) › [TDD - Test Driven Development](../f410-tdd-test-driven-development.md) › [Testando outras camadas](f410-m04-testando-outras-camadas.md)

← [Preparando estrutura de mocks](../m04-testando-outras-camadas/f410-m04-a08-preparando-estrutura-de-mocks.md) · [Implementando create booking](../m04-testando-outras-camadas/f410-m04-a10-implementando-create-booking.md) →

## Transcrição

**[00:00]** pessoal, no vídeo anterior eu falei aqui pra vocês que a gente criou esse cara que eu vou poder controlar o resultado que ele vai retornar esse cara que eu vou poder contornar também, conseguir resolver o resultado que ele vai retornar esse cara aqui eu também tenho controle e eu vou passar todos esses pra eu criar o meu novo booking service basicamente é isso que eu preciso fazer aqui, uma vez que eu tenho e eu vou passar todos esses para eu criar o meu novo Booking Service. Basicamente é isso que eu preciso fazer aqui. Uma vez que eu tenho o controle desses caras, eu posso brincar com eles de toda forma possível. Como assim brincar com esses caras de toda forma possível? Seguinte, olha só que interessante. Quando eu for trabalhar com o meu booking service na realidade o que vai acontecer é que eu preciso saber o resultado forçado do meu user e do meu property service como assim Wesley? Olha só que interessante, eu vou chegar aqui no meu deve criar uma reserva e eu vou falar o seguinte.

**[01:08]** Const mock property. Tá? Pro property. Aqui pra mim. Esse meu mock property, olha só o que eu vou falar com ele. Eu vou falar o seguinte. Toda vez que alguém pedir o ID desse cara, o resultado vai ser 1. Basicamente é isso. Então, toda vez que eu der um getID lá dentro do meu service, ok? O que vai acontecer? O getID do meu property vai retornar 1. Eu estou forçando isso. Toda vez que alguém chamar o isAvailable, ele vai retornar true aqui para mim.

**[02:00]** Porque isso aqui é um método que está dentro também lá do nosso resultado do nosso property. Legal? Toda vez que a gente tiver um validate guest count, eu vou retornar aqui pra ele nada. Porque a gente nem vai usar esse cara. Mas eu preciso definir. Toda vez que eu der um calculate total price, ele vai me retornar o valor de 500 aqui para mim. E aqui, por último, quando alguém der um ad booking, eu vou ter um jest que não vai fazer nada.

**[02:47]** Então, o que você pode perceber, galera? Toda vez que eu der um createbooking, eu vou ter que pegar uma nova property, e esse property vai poder retornar um erro para mim, ele vai poder fazer um monte de coisa, ele vai ter que verificar se a property está vebo, ele vai verificar se a quantidade de guests que eu estou passando é permitida, eu vou ter que ter para mim o valor dessa property, certo? Mas como eu não quero depender dos cálculos que a property faz, porque se ela estivesse com algum bug, poderia afetar o teste do meu booking, eu estou forçando os resultados que eu quero aqui para o meu teste ser controlado. E a mesma coisa eu vou fazer no meu mock user.

**[03:34]** Eu vou dar const mock user e nesse meu caso aqui eu vou fazer que o get id, eu quero que ele sempre retorne 1 aqui para mim. Beleza? E aqui eu vou colocar as n para eu poder passar isso por parâmetro onde eu quiser. Tá? Então, nesse momento agora, eu já estou numa situação mais confortável. Por quê? Porque o lance que vai acontecer aqui é o seguinte. Toda vez agora que eu precisar usar o meu Property Service, eu vou poder retornar o que eu estou querendo como resultado.

**[04:21]** Como assim? Olha só que interessante. Eu vou fazer agora assim, ó. mock-property-service.find-property-by-id.mock-resolved-value-mock-property. Por que eu estou fazendo isso aqui? Porque é o seguinte, você concorda comigo que pra eu conseguir reservar, criar um novo booking, eu preciso dar um find property by id? Preciso. Quando eu der um find property by id, quais são os resultados que eu vou ter? Vão ter esses resultados aqui. Quando algum método desses caras forem chamados. Entendeu? Qual outro cara que eu vou precisar fazer isso?

**[05:09]** É o user também. Porque quando eu for criar um novo booking, eu vou ter que dar um find a user by id para eu pegar os dados do usuário. E nesse caso, eu só preciso do id. Então, ele vai preencher aqui para mim. Então, find user by id mock resolved value aqui mim. Então find user by id mock resolved value aqui também. Então agora eu tô assim pronto pra eu testar as coisas da forma que eu quiser. Tá? Eu tenho meu create booking, o total price, esse cara tá aqui, o await fake booking repository, esse cara tá faltando um async aqui certo? então ó, os meus testes eles estão montados, agora o que que acontece? eu tenho o controle de quando eu buscar uma propriedade, eu ter os resultados da propriedade forçados quando eu busco um usuário eu tenho o resultado desses caras também forçado. Quando eu busco um usuário, eu tenho o resultado desses caras também forçado aqui comigo.

**[06:08]** Agora o que eu preciso fazer é implementar e fazer esse meu cara passar. Então perceba, galera, que sim, a gente gastou um tempo pra conseguir testar esses caras. Mas perceba, esse cara agora aqui, o meu booking service pra criar um novo booking, ele está totalmente abstraído por que que ele está abstraído? porque agora eu tenho controle do que está acontecendo nele e tendo esse controle eu consigo testar apenas ele, independente do resultado de property e independente do resultado de user no próximo vídeo a gente vai fazer essa implementação

---

← [Preparando estrutura de mocks](../m04-testando-outras-camadas/f410-m04-a08-preparando-estrutura-de-mocks.md) · [Implementando create booking](../m04-testando-outras-camadas/f410-m04-a10-implementando-create-booking.md) →
