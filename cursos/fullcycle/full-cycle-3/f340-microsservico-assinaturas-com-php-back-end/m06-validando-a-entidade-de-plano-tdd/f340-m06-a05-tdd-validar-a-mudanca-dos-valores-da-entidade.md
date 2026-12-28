---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Validando a Entidade de Plano + TDD"
aula: 5
titulo: "TDD validar a mudança dos valores da entidade"
duracao: "03:25"
status: transcrita
conteudo_id: 12780
video_id: "840d691f-6111-4c78-8aa6-273e309f9dd8"
temas: []
---

# TDD validar a mudança dos valores da entidade

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Validando a Entidade de Plano + TDD](f340-m06-validando-a-entidade-de-plano-tdd.md)

← [TDD adicionando comportamento na entidade](../m06-validando-a-entidade-de-plano-tdd/f340-m06-a04-tdd-adicionando-comportamento-na-entidade.md) · [Criando um trait para as entidades](../m06-validando-a-entidade-de-plano-tdd/f340-m06-a06-criando-um-trait-para-as-entidades.md) →

## Transcrição

**[00:00]** Então, continuando a nossa brincadeira, o que a gente tem que fazer agora? Vou duplicar este método aqui, este nosso teste. Só que ele tem que alterar, ele tem que se dar um exception. Então, eu vou close. Exception. Se você tentar passar um valor inválido, ele tem que esperar um exception. Então, eu tirei essas expectativas aqui. Porque a gente já testou lá em cima. O update não é preciso também, só que ele já vai atender muito bem. E aqui a gente faz o nosso close. Aqui no close, a gente verifica se tornou nosso EntityValidationException.

**[00:51]** Então, só para garantir também, se eu tentar, por exemplo, no caso aqui, passar um... dois caracteres. Ele tem que estourar esse exception. Então, por hora, se eu rodar aqui, vai falhar porque não vai estourar o exception. A gente não validou no update. Então, veja que não estourou nosso exception. Maravilha. Então, como a gente faz para estourar o exception? Vou deixar esse pescador aqui. É para o name. A gente vai visualizar para os dois. Então, basta vir aqui no nosso update. E nele também, a gente chama o nosso método. Nosso DisValidate. Só isso, já vai validar ele também. Se eu rodo agora, já deve passar.

**[01:36]** Assim eu espero. Passou. Maravilha. Então, eu vou fazer... Eu, obviamente, podia validar o meu exception também. Acho que não tem necessidade. A gente já fez ali em cima. A gente já fez no próprio DomainValidation. Agora, aqui a gente avisa para o nosso Description. Aqui no Description, eu podia passar mais caracteres, menos caracteres. Isso vale tanto para isso aqui. Eu podia ter mais um teste só para validar a quantidade de caracteres. Máxima, mínima. A gente já fez esse teste lá em cima. Já está ok. E... Vamos ver aqui. Vamos tentar passar um Description inválido. Então, aqui eu passo o nome correto. Porém, eu vou passar um Description inválida. Seja com muitos caracteres ou com poucos. Como eu disse, se você quiser ter um para validar muito e outro poucos, está certo também. Vou passar com dois caracteres só.

**[02:23]** Precisa ter no mínimo cinco. Então, isso aqui já deve quebrar. Vamos ver. Está correto. Agora, eu vou passar o Description inválido. Vamos ver. Maravilha. Isso aqui já validou certinho. Então, veja que estou recebendo exatamente como a gente espera. Então, com isso aí, a gente tem agora as ligações certinhas também. Garantindo que o estado de identidade continua correto, mesmo quando a gente altera os nossos propriedades. Seja o nome e a Description. Se eventualmente, como eu disse, tirar tivesse um ativo, por exemplo. Um ativo, por exemplo. A gente teria duas actions justamente para validar o IsActive.

**[03:10]** Ou seja, quando eu ativar essa entidade. E outro para validar também. Ou seja, teria que validar também o nosso deActive. Quando desativar essa entidade. Enfim, isso aqui já atendeu muito bem. E está funcionando. É isso aí. E bora continuar.

---

← [TDD adicionando comportamento na entidade](../m06-validando-a-entidade-de-plano-tdd/f340-m06-a04-tdd-adicionando-comportamento-na-entidade.md) · [Criando um trait para as entidades](../m06-validando-a-entidade-de-plano-tdd/f340-m06-a06-criando-um-trait-para-as-entidades.md) →
