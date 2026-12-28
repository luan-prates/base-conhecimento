---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "TDD - Test Driven Development"
modulo: "Implementando o sistema de reserva"
aula: 13
titulo: "Fazendo teste passar com grandes ressalvas"
duracao: "05:26"
status: transcrita
conteudo_id: 14897
video_id: "f4b2a351-38c9-4c53-adb1-488c978a543d"
temas: []
---

# Fazendo teste passar com grandes ressalvas

[Full Cycle 4.0](../../00-full-cycle-4.md) › [TDD - Test Driven Development](../f410-tdd-test-driven-development.md) › [Implementando o sistema de reserva](f410-m03-implementando-o-sistema-de-reserva.md)

← [Verificando disponibilidade com passo muito grande](../m03-implementando-o-sistema-de-reserva/f410-m03-a12-verificando-disponibilidade-com-passo-muito-grande.md) · [Implementando validações importantes para Booking](../m03-implementando-o-sistema-de-reserva/f410-m03-a14-implementando-validacoes-importantes-para-booking.md) →

## Transcrição

**[00:00]** bom pessoal, no vídeo anterior a gente mostrou aqui a salada que acontece quando você quer dar um passo maior que a perna eu na minha propriedade eu gerei aqui os meus bookings as minhas reservas aqui pra mim, verifiquei a disponibilidade ok, e já criei uma lista de bookings e já peguei pra eu conseguir adicionar um novo booking. Então perceba, nesse caso, o que eu fiz a mais? Eu chamei um método que não existia em uma outra classe, adicionei dois métodos que não necessitavam naquele momento serem adicionados para tentar fazer um teste e passar.

**[00:48]** E aí a gente começa a entrar em uma zona bem cinzenta que começa a ficar um pouco mais difícil para a gente começar a trabalhar. Mas vamos tentar pensar o seguinte. Eu já mudei o meu booking aqui com o meu get status e tudo mais. O que poderia fazer para o meu booking realmente funcionar ou qualquer coisa desse tipo? Como que eu poderia fazer com que o meu booking funcionasse ali nesse meu caso? Vamos voltar aqui na nossa classe de booking. Basicamente, essa nossa classe, ela não está nesse momento fazendo muita coisa, concorda comigo? Ela só tem get setter e a gente trabalhou aqui nela de uma forma extremamente superficial. Como que eu poderia melhorar essa classe para evitar esses tipos de problema que a gente acabou tendo aqui nesse caso, né? Basicamente, o nosso maior problema aqui é, na hora que a gente criou a nossa instância do booking, a gente fez isso, a gente deveria ter criado mais coisas, né?

**[02:02]** Em relação a isso. Além de implementar apenas getters e setters. A gente poderia colocar, vamos realizar uma reserva realmente. Vamos, por exemplo, validar um preço com desconto. Vamos, por exemplo, garantir que eu consiga realizar uma reserva. E aí as coisas têm que ir saindo do lugar. Então, como que a gente dá, nesse caso, passos para trás? Então, esse aqui é o nosso ponto. Fiz besteira de sair mexendo em um monte de coisa e agora eu preciso dar um passo para trás. O que eu tenho que fazer? bom, tá na cara que se eu saio criando um monte de método e eu não testo eu já quebrei a minha regra aqui do TDD, tá? porque o meu objetivo era fazer esse teste passar e isso aqui acabou gerando uma salada generalizada porque, primeiro, quando eu dou um new booking aqui, ele tem que realmente fazer uma reserva, mas na minha classe aqui de booking, eu não estou fazendo absolutamente nada para que isso possa acontecer.

**[03:18]** Então, como que eu posso realmente fazer a minha reserva aqui do meu booking aqui nesse caso? Seguinte, a minha reserva aqui do meu booking aqui nesse caso, tá? Seguinte, a minha propriedade, tá? A gente precisa mudar ela, basicamente é isso que acaba acontecendo, né? Então, o que eu poderia fazer aqui é, na hora que eu crio, tá? Um novo agendamento, o que eu posso fazer? Eu posso dar aqui property ponto adbooking e eu passo um this, ou seja, nessa minha lista da minha propriedade de adbooking, eu estou adicionando essa reserva aqui dentro. Concordam comigo?

**[04:06]** Então, a grande sacada tá aqui, ó. Adicionei o novo booking, né? Mas, a gente começa a perceber que, mesmo na hora da gente criar, né, esses tipos de cara, talvez aqui o nosso teste passe agora. E passou. por quê? porque na hora que eu rodei esse cara aqui né, o que que aconteceu? ele realmente fez uma reserva mas o nosso maior ponto aqui é que o nosso booking ele está extremamente frágil e o porquê que eu digo que ele está extremamente frágil? ele está frágil porque ele praticamente não valida nada entende? então, como que a gente começa a dar aqueles passos para trás?

**[04:54]** então, vamos nessa na hora que a gente cria um novo booking a gente tem que verificar, por exemplo se aquela propriedade permite aquele número máximo de guests a gente tem que verificar se aquela propriedade permite aquele número máximo de guests, a gente tem que verificar se aquela propriedade tá disponível pra aquela data né, a gente tem que verificar se o número de hóspedes não é maior que 10, então a gente tem um monte de coisa que a gente pode validar na hora que a gente tá criando realmente o nosso projeto, então vamos fazer isso no próximo vídeo, mas perceba galera como é fácil perder a mão, vamos nessa

---

← [Verificando disponibilidade com passo muito grande](../m03-implementando-o-sistema-de-reserva/f410-m03-a12-verificando-disponibilidade-com-passo-muito-grande.md) · [Implementando validações importantes para Booking](../m03-implementando-o-sistema-de-reserva/f410-m03-a14-implementando-validacoes-importantes-para-booking.md) →
