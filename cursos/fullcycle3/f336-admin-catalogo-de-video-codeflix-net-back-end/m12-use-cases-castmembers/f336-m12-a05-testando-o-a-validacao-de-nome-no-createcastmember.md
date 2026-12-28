---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Use Cases CastMembers"
aula: 5
titulo: "Testando o a validação de nome no CreateCastMember"
duracao: "05:58"
status: transcrita
conteudo_id: 8858
video_id: "704932e2-6d93-490b-9c72-8ad84e862818"
temas: []
---

# Testando o a validação de nome no CreateCastMember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Use Cases CastMembers](f336-m12-use-cases-castmembers.md)

← [Refactoring no teste e no use case](../m12-use-cases-castmembers/f336-m12-a04-refactoring-no-teste-e-no-use-case.md) · [Teste do GetCastMember](../m12-use-cases-castmembers/f336-m12-a06-teste-do-getcastmember.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Na próxima aula a gente vai dar para o segmento, né, o nosso Corner Case do Create Cache Member. A gente já fez aqui, né, tá tudo passando, bonitinho. Na última aula a gente implementou, de fato, esse cara aqui no nosso Application, Use Cases, Cache Member, Create Cache Member, tá todo mundo aqui. Então, aqui no Create Cache Member, né, eu... deixa eu só tirar esse cara daqui... eu inseri, né, comitei, a gente fez o teste também, tá passando, tudo bonitinho, a gente refaturou. Então, belezinha. Nessa aula aqui, então, a gente vai partir para o Corner Case, né. Qual que é o Corner Case? É quando o nome for vazio, né, ou, eventualmente, o nome for nulo. Acho que aqui... eu coloquei para ele não receber nulo. É, não tá nulo, mas a gente vai inserir um nulo aqui só para a gente fazer o teste mesmo, ok?

**[00:51]** Mas, então, nessa aula a gente vai fazer esse Corner Case, né. E aí, a hora que eu passar os dados inválidos, eu espero que essa exception seja dada e eu recebo aqui por fora, né, eu recebo aqui por fora do meu Use Case essa exception. Esse teste é mais para ver se, pô, nenhuma alteração futura vai alterar algum fluxo que eu vou acabar não sabendo dessa exception por fora do Use Case, beleza? Então, vamos lá. Vamos pegar os testes aqui que a gente fez. Teste de integração, Application, Cache Member, Create Cache Member e vamos lá para o nosso teste. Ok, então, a gente já tem o nosso teste felizinho. A gente vai criar um segundo caso. Eu vou até pegar a mesma base desse aqui. Beleza. Vai ser o... né?

**[01:38]** TrollsWhenNameInvalid. Invalid name, na verdade, né? Invalid name. Beleza. TrollWhenInvalidName. E o que faremos aqui é que a gente pode usar igual a gente fez o Theory, né? Theory. Theory. Ok. E aqui ele está dando ruim porque ele fala que eu preciso de um parâmetro agora, né? Mas vamos lá. Nosso InlineData, primeiro, vai ser vazio. Segundo vai ser dois espaços vazios. Vazio, vazio. E o terceiro aqui vai ser nulo, né? Nulo.

**[02:24]** Então, aqui eu coloco que eu vou receber uma String no label que vai ser o meu Name. Ok. E aqui, em vez de criar, eu vou colocar o Name. Name. E o nosso carinha aqui, na verdade, né? Ele vai ser uma ActionVarAction. Então, aí eu vou mandar para essa Action. Opa. Isso. E o que eu vou dar de Assert aqui, na verdade, tem que ser isso aqui. Isso. E o que eu vou dar de Assert aqui vai ser, na verdade, só se ela soltou o exception. Então, o meu Assert aqui é Action.

**[03:14]** Action. CouldThrow. Na verdade, não é throwAcing, é só throw. ChooseThrows. Ah, não. Na verdade, é throwAcing sim, né? Estou viajando. É throwAcing sim. Sim, é uma peça de throwAcing. O que ela tem que jogar, de maneira assíncrona? Uma EntityValidationException. Ok, uma EntityValidationException será jogada. Ponto. WithMessage. Então, a mensagem que eu espero que venha nessa exception, conforme a gente já viu ali, é uma NameShouldNotBeEmptyOrNull.

**[04:11]** É isso. Aqui ele está reclamando porque esse cara aqui é assíncrono. Então, ok. Vamos rolar esse cara para ver. Na verdade, em tese já vai dar certo. O teste é mais para a gente se certificar, mas é algo que a gente já fez, porque é a entidade que vai soltar esse exception, então ela já está configurada para soltar. Era mais para a gente confirmar se realmente é isso que vai acontecer. Engraçado que aquele não reclamou. Ah, reclamou sim. Na verdade, eu vou soltar ele e parar ele da warning. Mas, na verdade, vai vir o null sim, mas eu vou deixar ele. Vou mandar bala. Ok, então. E bom, teria também algumas maneiras de fazer, né? O botnet tem as novidades, que a gente poderia até fazer uma exclamação em exclamação aqui, né?

**[05:00]** Lá no nosso próprio, por exemplo, aqui. Nosso próprio request ou na nossa entidade. A gente poderia vir aqui e dar exclamação em exclamação, que ele já verifica e solta a exception se é null. Acho que aqui ele não está dando, porque o parâmetro é null. Ok, aqui eu ainda não liberei as novas versões aqui do C Sharp, mas vai ter essa função e também ela pode ser usada. Nesse caso aqui, eu ainda daria a preferência para fazer a minha exception, só para ele soltar a exception de entidade, para eu saber onde que deu, porque deu com as informações do domínio ali. Beleza? Mas bom, essa aula aqui, acho que era isso, né? A gente fez aí o nosso teste do Corner Case. Então, acredito que a gente já cobriu aí o nosso create todo, né?

**[05:45]** A gente criou e a gente verificou a validação. Ele só tem uma validação, então é isso aí. Fechamos aí o nosso primeiro Use Case, que é o de createCastMember. Na próxima aula, a gente parte para o próximo. Beleza? Obrigadão e até a próxima aula. Valeu, hein?

---

← [Refactoring no teste e no use case](../m12-use-cases-castmembers/f336-m12-a04-refactoring-no-teste-e-no-use-case.md) · [Teste do GetCastMember](../m12-use-cases-castmembers/f336-m12-a06-teste-do-getcastmember.md) →
