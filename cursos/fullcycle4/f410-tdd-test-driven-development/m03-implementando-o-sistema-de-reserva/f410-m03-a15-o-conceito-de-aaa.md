---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "TDD - Test Driven Development"
modulo: "Implementando o sistema de reserva"
aula: 15
titulo: "O conceito de AAA"
duracao: "07:25"
status: transcrita
conteudo_id: 14899
video_id: "90ae3cb7-62cf-4ea6-abf3-6cd7f830871c"
temas: []
---

# O conceito de AAA

[Full Cycle 4.0](../../00-full-cycle-4.md) › [TDD - Test Driven Development](../f410-tdd-test-driven-development.md) › [Implementando o sistema de reserva](f410-m03-implementando-o-sistema-de-reserva.md)

← [Implementando validações importantes para Booking](../m03-implementando-o-sistema-de-reserva/f410-m03-a14-implementando-validacoes-importantes-para-booking.md) · [Discussão sobre isolamento de unidades](../m03-implementando-o-sistema-de-reserva/f410-m03-a16-discussao-sobre-isolamento-de-unidades.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior a gente colocou algumas validações e nós estávamos falando sobre regras diferentes de uma reserva e cálculo de preços também de regras diferentes de uma propriedade. Então, tudo que eu estou falando aqui de booking é quando eu realizo uma reserva, qual o comportamento que vai acontecer. Tudo que eu falo de teste de propriedade é quando eu trabalho com a propriedade e pego o resultado que vai acontecer. Nesse caso, o meu booking depende da minha propriedade e os dados da minha propriedade afetam o meu booking. E aí, os testes começam a ficar cada vez mais integrados, se você perceber. E, obviamente, que isso vai depender muito também de camadas de abstração. Como eu falei pra você, eu poderia ter interfaces de propriedades diferentes e coisas desse tipo pra evitar comportamentos estranhos ou dependências grandes em teste de unidade.

**[00:58]** Mas isso, ele sempre vai depender do bom senso do desenvolvedor, do nível de abstração que ele quer manter na aplicação. Se é uma aplicação tão específica de reserva, obviamente aqui a gente deveria ter diversas abstrações, diversas interfaces, diversos padrões. Dependendo do nível de especificidade de outra aplicação, as abstrações são diferentes. Então depende muito do design do seu só. Mas de uma forma ou de outra aplicação, as abstrações são diferentes. Então, depende muito do design do seu SOC. Mas, de uma forma ou de outra, a gente sabe que, estando esse acoplamento claro aqui entre propriedade e usuário, a gente precisa, por exemplo, pontos importantes. Eu garanto que a minha reserva vai ser feita, mas eu tenho que garantir que o preço está calculado corretamente.

**[01:45]** Então, eu posso colocar assim, por exemplo, no meu booking aqui, né? Deve calcular o preço total com o desconto, tá? Então eu quero verificar aquele preço lá dos 10%, né? E novamente, não é só o preço com desconto, o preço sem desconto também. Então, é importante saber, eu não estou cobrindo todos os testes e todas as possibilidades, com desconto, sem desconto, mas eu estou aqui meio que fazendo o meu ponto para você lembrar que a gente está trabalhando dessa forma. Então, eu vou aqui pegar uma propriedade. Então, eu vou pegar aqui uma propriedade bem bonitona eu preciso aqui nessa propriedade de um usuário eu preciso nesse meu caso de um start date um end date, né ou um date range aqui, né const date range, e nesse meu caso aqui, né, no meu date range eu vou colocar, sei lá, 0, 1 aqui, e vou colocar aqui dia 10, tá, vou ficar aqui 10 dias nesse lugar, e aí o que que vai acontecer?

**[02:58]** Eu vou agora agir, então eu vou colocar const booking é igual a new booking, vou passar a propriedade, usuário, data range e a quantidade aqui de pessoas. Agora o que eu vou fazer? Eu vou esperar alguma coisa. O que eu expect? Eu vou colocar booking, por exemplo get total price e eu espero que esse preço seja vamos fazer a conta o valor que a gente está colocando eu vou colocar aqui 300 e a gente vai ficar 9 noites no dia 1 ao dia 9 então isso significa que o resultado aqui ele tem que ser 300 vezes 9 dias, vezes 0.9, né?

**[03:51]** Que é a regrinha que a gente está colocando. Ou seja, com aqueles 10% de desconto. E agora, galera, eu não sei se você percebeu que a gente está usando um padrão quase que o tempo todo na hora que a gente trabalha. Que é o quê? Você concorda aqui comigo que eu estou aqui construindo os meus objetos, eu estou arranjando como que eu vou trabalhar com esse meu teste? Então vamos dizer aqui que isso aqui é um A. A gente vai entender o porquê. A de Arrange, ou seja, estou ajustando, estou preparando os meus testes. A gente tem um outro A aqui, que a gente chama de Act, que é quando a gente executa a ação que a gente quer realizar. E a gente tem um outro A aqui, que é chamado de Assert.

**[04:42]** Então, toda vez que alguém estiver falando para você sobre testes, entenda que eles podem falar AAA, os três As, o nome que quiser, mas entenda que é arrange, act e assert, tá? Basicamente, é isso que acontece. Eu preparo, eu realizo a ação e eu espero um determinado resultado, beleza? E agora, fazendo isso, como que eu implemento aqui nesse caso, né? Eu tenho que pegar o getTotalPrice, que é o cara que eu vou trabalhar, né? Então, como que eu vou fazer? Eu vou criar um método chamado getTotalPrice, provavelmente, né? E aí, nesse getTotalPrice, eu vou trabalhar aqui com ele.

**[05:31]** Então, eu preciso desse getTotalPrice aqui para mim. Então, vamos lá. Eu vou chegar aqui no meu booking. Vou criar uma propriedade aqui para mim, bem bonitona, chamada de total price. Private, total price number aqui para mim. O total price, nesse caso aqui, ele não entra no meu construtor, não vou mudar a assinatura, mas toda vez que eu for criar uma nova uma nova uma nova reserva, eu tenho que calcular o price, então eu vou colocar this ponto total price é igual a property calculate total price e eu vou passar o date range então basicamente eu estou falando que o preço dessa reserva é o valor do preço da minha da minha propriedade.

**[06:29]** Lembrando que isso não necessariamente pode ser uma verdade, tá? Na nossa regra de negócio, como a gente definiu, é. Mas aqui eu poderia colocar mais taxa de serviço, por exemplo, entendeu? Mas nesse caso, não. Eu estou colocando que o total price é esse cara. E agora, o que eu vou fazer? Eu vou criar um getter aqui chamado de total price, vou rodar e, em tese, tem que passar aqui o meu teste. Então, o que a gente entendeu aqui, galera? A gente falou rapidamente sobre o AAA aqui, os três As, e a gente viu que pra criar um Get Total Price, o que eu tive que fazer é, na hora que eu recebo o cara, eu faço o cálculo do Total Price baseado no valor da propriedade.

**[07:15]** Então, fizemos o teste passar, de uma forma bem simples, sem estresse, e bora aí continuar, porque tem bastante detalhe ainda pra gente ajustar aqui com os

---

← [Implementando validações importantes para Booking](../m03-implementando-o-sistema-de-reserva/f410-m03-a14-implementando-validacoes-importantes-para-booking.md) · [Discussão sobre isolamento de unidades](../m03-implementando-o-sistema-de-reserva/f410-m03-a16-discussao-sobre-isolamento-de-unidades.md) →
