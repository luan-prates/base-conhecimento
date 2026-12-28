---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Kafka listener do CDC de Categoria"
aula: 10
titulo: "Mais testes integrados do kafka listener de categoria"
duracao: "14:37"
status: transcrita
conteudo_id: 11823
video_id: "d7906c0e-ce6a-4ca8-a6cb-66effaa276fd"
temas: []
---

# Mais testes integrados do kafka listener de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Kafka listener do CDC de Categoria](f334-m09-kafka-listener-do-cdc-de-categoria.md)

← [Testes integrados do kafka listener de categoria](../m09-kafka-listener-do-cdc-de-categoria/f334-m09-a09-testes-integrados-do-kafka-listener-de-categoria.md) · [Boas-vindas ao módulo de rest client de categoria](../m10-rest-client-de-categoria/f334-m10-a01-boas-vindas-ao-modulo-de-rest-client-de-categoria.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula. E bom, na aula de hoje a gente precisa fazer os outros cenários de teste que ficou faltando. A gente fez o primeiro cenário que é receber uma mensagem válida que lança uma exception que ela vai ser retentada as vezes que a gente configurou e que ela vai cair na DLT uma vez o que eu acho interessante só pra gente fazer um recap aqui eu acho interessante a gente ter algumas algumas variáveis na verdade algumas constantes locais pra deixar mais explícito as coisas que a gente tá verificando aqui, então ó expected max attempts é 4, né, então a gente tira esse número mágico daqui, ó aí usa o 4 expected max DLT Attempts Uma Aqui a mesma coisa né Final Expected Main Topic É esse aqui E ai a gente tem as outras também, expected, 0 topic, retry 1, retry 2.

**[01:50]** Acho que fica mais coeso com o que realmente a lib chama, né? E o nome do tópico. Então, 012, 012. E a gente passa a utilizar aqui pa pa, e aí é 12 E por último expected DLT topic e por último expect dlt topic bacana então agora a gente já não tem mais números mágicos né é usar as associações e o que a gente espera agora está explícito então se a gente quebrar algum se mudar alguma gente mudar alguma coisa aqui, por exemplo, tirar isso aqui, mudar, vamos colocar o outro, with delay, a gente vai ver se o teste falhar, porque o nome do tópico vai mudar, certo? É bastante importante isso.

**[03:13]** Vai deixar bem explícito que o que estava sendo esperado não está condizendo. Então, falhou aqui. O nome do tópico mudou de 0 para 1000, porque é o delay, 1 segundo. Show de bola. O que mais a gente pode testar aqui que faltou? caminho feliz então a given valid response from handler should end the operation Então isso aqui não vai ter, vai ter só o main tópico, max attempts 1, DLT 0. Então isso aqui vai para a vala, ou melhor, a gente nem precisa verificar mais isso aqui, o tópico já está verificado corretamente.

**[04:22]** Então o que a gente vai verificar aqui? Esse do Answer, na verdade, vai ser um, vamos ver aqui, o Update, ou melhor, Save, o Save ele recebe uma categoria e retorna uma categoria, então ele vai receber isso aqui e vai retornar uma categoria do return aulas agora a gente precisa também mocar o optional.off do nosso querido category gateway execute ele recebe na verdade é execute não, category rg n ele vai retornar esse optional aqui né essa é a assinatura dele e aí o category gateway vai receber esse cara aqui show de bola verify, categoryGateway times 1 e ai cadê categoryOfId eqaulas.id isso aqui também, vai pra vala verify category save category use case times 1, execute e aqui a gente até pode usar por exemplo um arg that t .id

**[06:04]** . tt.id ou seja o parâmetro que foi passado aqui tem que dar match com o que está lá em cima na verdade não precisa nem ser dessa forma eu estou moscando pode ser um equ direto porque ele vai ser o mesmo objeto que eu tinha retornado given a valid response from handler na verdade given a valid response from handler and update goes ok should end operation então vamos fazer o seguinte, given update operation when process goes ok should end operation e aqui vai passar um update beleza vamos colocar mais um aqui given create operation o create também deve cair aqui no mesmo lugar show de bola vamos fazer um processo para o delete delete operation delete para o delete delete operation

**[07:46]** delete a diferença agora é que ele vai para o delete e que ele não vai precisar do gateway aqui mockado delete eq aulas ponto id show de bola e aí por último eu queria mostrar pra vocês uma maneira de testar os tópicos né então como que a gente consegue testar os tópicos vou copiar isso aqui vou criar um novo teste aqui em cima, public void test categories topics. E a gente vai colocar um teste aqui. given when admin.listtopics.listing.get pra ele fazer uma chamada bloqueante e ficar aqui até retornar var actual topics e aí ele vai lançar um ThrowsException E aí aqui Then O actual topic Ele vai ter tudo, então o que a gente tem que fazer Vamos verificar Se cada um desses tópicos aqui São vários e existem lá dentro A gente não precisa verificar Fazer um filtro por cat Vamos verificar só que todos eles estão ali dentro

**[09:27]** contains all e a gente vai colocar aqui collections list.of e aí todos os elementos aqui ó, expected main topic, expected DLT, expected retry zero, expected retry two e one. Deixa eu só ver o que que ele retorna aqui, ah, ele retorna uma collection de topics em listing. Então vamos fazer o seguinte, vamos fazer diferente. .stream.find, opa, ponto. Cadê? Map. It, it.name .

**[10:30]** deixa eu pensar agora qual maneira que a gente pode fazer ele não é nem all match, nem any match hum nem nMatch vamos ver se tem algum que funciona de maneira mais útil, mas não tem o que dá pra fazer já sei o 2set acho que o 2set é o mais eficiente nesse cenário final var topics e aí simplesmente assertions, assert true, 1, 2, 3, 4, 5 é...

**[11:28]** vamos editar um por um assert true topics.contains expected main entenderam a ideia? topics.contains expected retry 0 copiar isso aqui que acho que vai ficar mais rápido né colocar tudo aqui 1, 2 e aí expected DLT e aí obviamente né esse cara aqui ó pode vir pra cá, mais coeso é que o top que esse aqui é vamos fazer uma linda direto aqui ó perfeito, e aqui replace, show de bola actual, alt j colamos aqui excelente, então vamos rodar todos os testes, pra garantir que está tudo funcionando, então testamos os nomes dos tópicos, que eles estão corretos e que existem aqui a gente também acabou verificando o nome dos tópicos versus as retentativas e que as retentativas estão funcionando corretamente nesses outros, cara, a gente também acabou verificando o nome dos tópicos versus as retentativas e que as retentativas estão funcionando corretamente.

**[12:48]** Nesses outros, a gente está fazendo uma verificação de tipo de operação versus qual use case que ele está caindo. Então, temos aqui o do update, temos aqui o do create e temos aqui o do delete. Então, está bem coberto né diga-se de passagem então tá fazendo já as retentativas aqui o update operation em process go que a pera aí que Introduzi um bug aqui, gente. Introduzi um bug, ó. Faltou isso aqui, ó. O updateOperation não pode ser simplesmente um doReturn aqui.

**[13:35]** Precisa do countDownlet. Então, esse aqui, ó. Ele vai retornar aulas. Aulas? O que ele retorna? É, retorna aulas, retorna aulas, mas obviamente ele precisa do let, e é basicamente só aqui, só que ele retorna nulo, porque ele é void. Agora sim, esse countdown tem que sempre ser feito, porque senão ele vai ficar travado aqui infinitamente até que estoure o 1 minuto de timeout. Todos já passaram, falta só isso aqui que é mais demorado mesmo por conta de fazer o teste em todos os retries.

**[14:31]** Mas é isso. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Testes integrados do kafka listener de categoria](../m09-kafka-listener-do-cdc-de-categoria/f334-m09-a09-testes-integrados-do-kafka-listener-de-categoria.md) · [Boas-vindas ao módulo de rest client de categoria](../m10-rest-client-de-categoria/f334-m10-a01-boas-vindas-ao-modulo-de-rest-client-de-categoria.md) →
