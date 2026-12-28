---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "TDD - Test Driven Development"
modulo: "Implementando o sistema de reserva"
aula: 11
titulo: "Criando entidade Booking"
duracao: "09:16"
status: transcrita
conteudo_id: 14895
video_id: "02701145-7798-4644-b3a8-4acd3a4aa085"
temas: []
---

# Criando entidade Booking

[Full Cycle 4.0](../../00-full-cycle-4.md) › [TDD - Test Driven Development](../f410-tdd-test-driven-development.md) › [Implementando o sistema de reserva](f410-m03-implementando-o-sistema-de-reserva.md)

← [Aplicando regras de negócio para precificação](../m03-implementando-o-sistema-de-reserva/f410-m03-a10-aplicando-regras-de-negocio-para-precificacao.md) · [Verificando disponibilidade com passo muito grande](../m03-implementando-o-sistema-de-reserva/f410-m03-a12-verificando-disponibilidade-com-passo-muito-grande.md) →

## Transcrição

**[00:00]** bom pessoal, agora que a gente criou minimamente aqui algumas validações pra propriedades a gente vai fazer uma das partes que é o coração da nossa aplicação, que é a parte de reservas então eu vou chamar isso de booking então vamos lá, eu vou criar aqui um booking .test .ts beleza? então vamos lá e no nosso booking.test.ts a gente vai colocar aqui então, describe a booking aqui pra mim, só pra saber que a gente tá falando de teste de caso de booking, o booking nesse caso aqui eu vou falar da entity dele e agora a gente vai começar a escrever, a gente tem regras novamente de bookings mas a gente precisa criar uma nova reserva então vamos começar mais ou menos da mesma pegada que nós fizemos com a propriedade vamos criar uma instância com todos os atributos que a gente precisa então vamos lá, vou colocar deve criar uma instância de booking com todos os atributos.

**[01:06]** Legal? Aqui, basicamente é isso, né? Aqui pra gente trabalhar com esse cara. Então, quais são esses caras? Então, vamos pensar. Pra eu criar um Booking, eu preciso de uma propriedade. Entende? E aí, novamente, a gente cai naquela história do acoplamento, tá? E aí eu já tenho que concordar com você que durante o design de um software, esse tipo de coisa agora, você deveria ter cuidado. Por exemplo, eu tenho uma propriedade, mas eu posso ter diversos tipos de propriedade. Eu posso ter uma propriedade, sei lá, de férias, eu posso ter uma propriedade industrial, eu posso ter diversas propriedades.

**[01:52]** Então, provavelmente, na hora de desenhar um software desse tipo, se eu tenho diversos tipos, e essas propriedades podem ter mudanças até meio que radicais, eu poderia, assim sim ter uma interface de propriedades, aí o meu booking aqui, ele depende dessa interface, para a gente conseguir trabalhar e tudo mais. Não é esse o nosso caso, eu não estou preocupado com esses tipos de abstração, porque nesse momento aqui o meu ponto é ensinar você a testar, e não é ensinar você a trabalhar com orientação a objetos especificamente, com injeção de dependência, inversão de controle e tudo mais. Mas somente para ressaltar, para quando você estiver assistindo esse curso aqui, você não falar, nossa, o Wesley não bota interface para nada, a abstração dele está totalmente acoplado, e sim, está acoplado aqui, estou dependendo diretamente de propriedade.

**[02:44]** E, obviamente, estou dependendo diretamente de propriedade e obviamente que dependendo como o software evolui o que eu posso fazer na realidade é ir desacoplando isso, mas uma vez que eu tenho os testes definidos eu não tenho medo de refatorar porque eu teria se os meus testes estão claros, entende? Então isso aí é um ponto importante pra refletir também tá? Então nesse caso vai acoplado mesmo, então vou colocar aqui property é igual a new property aqui como a gente já tá acostumado property aqui pra mim tem hora que esse cara aqui não ajuda e na minha property aqui eu tenho uma propriedade 1 eu tenho a minha casa eu tenho a minha casa, eu tenho a minha descrição eu tenho aqui 4 caras e eu tenho aqui 100 vou importar agora aqui então importe a minha property o que ele encontrou aqui minha property vamos aqui importar manual mesmo minha property, o que que ele encontrou aqui, minha property?

**[03:45]** pá vamos aqui importar manual mesmo beleza, então aqui tenho a minha property aqui criada aí pra eu também fazer um booking eu preciso do usuário, certo? então eu vou colocar user é igual a new user tá? o nome desse cara aqui eu vou colocar aqui João Silva, que a gente tava fazendo João Silva aqui pra mim e novamente eu preciso do usuário e daí novamente a gente tem as questões do acoplamento como a gente tava falando e por último eu preciso do date range também tá? porque com o date range, eu consigo...

**[04:31]** passar pra eu criar o meu cara aqui. Então vamos lá, date range, e eu vou colocar aqui, sei lá, 2024, ou 2025, 2026, tanto faz, 12, 20, eu vou começar a colocar 2003, tá? Só pra... Ah, depois eu vou colocar 2024, 12, 25, aqui no Natal, bonitinho aqui pra mim, e tenho que importar também o date range aqui pra mim. Beleza? Importado, agora a gente precisa fazer a nossa reserva. Uma vez que eu construir esses meus caras aqui, a gente pode ir para a parte de importar.

**[05:18]** Legal? E com o tempo, pessoal, vocês vão perceber que existem patterns que ajudam a fazer a construção desses objetos para você não ficar criando sempre na mão, como um test data builder e coisas desse tipo, tá? Mas o nosso foco aqui mais nesse momento é test-driven development, tá? Então eu vou colocar aqui, ó, new booking. E eu vou passar aqui, ó, o que eu preciso no booking? Eu preciso do ID desse cara, eu preciso de uma propriedade, tá? Eu preciso de um usuário, um data range, e aqui, tá? No meu booking, eu também preciso quantos guests, né? Quantos hóspedes eu vou ter. Então eu vou colocar aqui dois. Legal? Então, esse aqui é um ponto, né? E eu sei que vai passar porque aqui o meu máximo é 4. Beleza?

**[06:10]** E com isso, com esse booking aqui, o que eu vou esperar? Eu vou esperar que o booking que o meu booking tá difícil digitar booking booking.getId c1 o expect book.getProperty c a minha property o user, seu user o dateRange, seu dataRange e o guest get guestCount seja 2, tá? guest get guest count seja 2, tá? Então, é isso que eu estou esperando nesse momento, obviamente o meu teste não vai passar beleza? E agora novamente, eu vou criar o meu arquivo booking a .ts e agora esse meu booking .ts vai ser o cara que vai fazer a nossa mágica, então novamente eu vou dar um export aqui pra mim class booking vou passar o meu construtor no meu construtor eu vou precisar de um id, que é uma string, uma property, que é uma property, o guest, que é um usuário, tá?

**[07:36]** O date range, que é um date range, e um guest count, aqui que é um number, aqui pra mim. E obviamente, aqui eu preciso importar os caras, né? Então, vou importar o date range, o id property user e o date range aqui para mim. E aqui eu vou ter de cara, né? É meu booking aqui. Deixa eu importar esse cara aqui. E o Booking. Import Booking aqui pra mim. Vão faltar os meus métodos que eu preciso implementar, né? Então, vamos lá como é que ficam esses caras. Deixa eu só... Nesse caso, eu preciso criar os atributos, né?

**[08:26]** Então, vamos lá private, read only id string property guest, date range guest count aqui pra mim e aqui novamente eu preciso fazer this.id this.property, this.data range guest count aqui pra mim, e agora eu preciso preciso fazer dis.id, dis.property, dis.dataRange, a guestCount aqui pra mim. E agora eu preciso dos getters e setters, né? E novamente, vamos aqui com inteligência artificial pra gerar esse autocomplete aqui pra mim, porque fora disso eu não preciso de mais nada pra tentar passar meus testes. Vamos ver se meus testes passaram. Maravilha, tô com a minha primeira etapa feita, que é criar os meus, a minha, vamos dizer, a minha assinatura da minha classe, né, fazer os meus pontos principais aqui funcionarem. Vamos seguir.

---

← [Aplicando regras de negócio para precificação](../m03-implementando-o-sistema-de-reserva/f410-m03-a10-aplicando-regras-de-negocio-para-precificacao.md) · [Verificando disponibilidade com passo muito grande](../m03-implementando-o-sistema-de-reserva/f410-m03-a12-verificando-disponibilidade-com-passo-muito-grande.md) →
