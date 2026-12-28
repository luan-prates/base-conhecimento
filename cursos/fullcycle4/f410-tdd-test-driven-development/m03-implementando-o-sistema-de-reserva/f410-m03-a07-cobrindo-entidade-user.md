---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "TDD - Test Driven Development"
modulo: "Implementando o sistema de reserva"
aula: 7
titulo: "Cobrindo entidade User"
duracao: "07:35"
status: transcrita
conteudo_id: 14891
video_id: "b056c807-8e22-4d77-85e6-281c33d3fe0f"
temas: []
---

# Cobrindo entidade User

[Full Cycle 4.0](../../00-full-cycle-4.md) › [TDD - Test Driven Development](../f410-tdd-test-driven-development.md) › [Implementando o sistema de reserva](f410-m03-implementando-o-sistema-de-reserva.md)

← [Possibilidade de refatorar sem medo](../m03-implementando-o-sistema-de-reserva/f410-m03-a06-possibilidade-de-refatorar-sem-medo.md) · [Iniciando com Property](../m03-implementando-o-sistema-de-reserva/f410-m03-a08-iniciando-com-property.md) →

## Transcrição

**[00:00]** E pessoal, seguinte, tá? Agora que a gente tem esse Data Range, Date Range na realidade, né? Eu quero mudar e fazer uma implementação bem rápida, mais simples possível, tá? Da nossa parte de usuário. Basicamente é um usuário com o nome dele ali. A gente não precisa nada além disso, principalmente nesse momento, porque o maior foco aqui da nossa aplicação, no final das contas, é fazer essa parte de propriedades, o agendamento. E para isso a gente tem que ter uma pessoa. Então, aqui dentro dessa pasta domain, eu vou criar uma pasta chamada de entity, tá? Então, entities, aqui para mim. E aqui eu vou criar o nosso primeiro cara, que vai ser o nosso user.test.ts.

**[00:48]** Galera, esse caso aqui, tá? É o caso mais simples do mundo, porque eu não tô colocando regras específicas nele, tá? Eu só tô marcando ele realmente aqui, porque o nosso foco ele está muito mais, como eu acabei de falar, nas reservas e tudo mais, né? Eu não quero chegar no detalhe, no detalhe nesse caso. Então eu vou colocar aqui, ó, describe, né? Eu vou colocar o nosso cara aqui, ó, user entity aqui pra gente, tá? E aqui eu vou colocar o seguinte, it, e eu vou colocar assim, ó, deve criar uma instância de user com id e nome.

**[01:34]** Basicamente é isso que eu quero que ele faça. E vamos fazer essa parada funcionar. Então como é que eu quero, como que eu imagino isso? Eu imagino que eu vou ter um novo usuário, certo? E nesse, opa, meu copilot aqui está muito louco, né? Eu vou colocar um usuário, meu Deus. E nesse usuário eu vou passar um id, que pode ser um ou pode ser um uuid, pode ser o que for, eu vou deixar ele como string mesmo, como texto. E eu vou colocar aqui o meu João Silva aqui para mim. Beleza? Então tem o meu cara aqui, e agora eu vou dar um expect user a get id to be 1, e eu vou esperar que o user.getName, e o getId aqui, e o getName seja João Silva.

**[02:31]** Obviamente que esse teste não vai passar, porque o arquivo nem existe, e ele já está trabalhando, ele já está mostrando isso aqui para mim. Então eu já vou criar aqui a minha entidade, eu vou colocar user.test, quer dizer, user.ts, e agora o nosso objetivo aqui simplesmente é fazer esse nosso código passar, né? Então eu vou dar aqui um export class user aqui para mim, e eu vou definir aqui o meu construtor. O meu construtor vai ter um id, que é uma string, e eu vou ter um name, que também é uma string, né? E aqui é o cara que eu vou importar o meu usuário aqui, né? Na hora que ele for trabalhar aqui pra eu conseguir utilizar, né? Então eu vou dar aqui o meu import user.user aqui pra mim.

**[03:20]** E aqui, se você perceber, ó, ele já deu um erro aqui para mim. Por quê? O meu teste, eu estou exigindo aqui uma string. E aqui, na minha classe, eu estou passando um número. Então, se eu fosse apenas trabalhar dessa forma aqui, ainda assim, eu já ia ter problema rodando, porque a minha assinatura não está batendo. Então, nesse caso aqui, eu vou colocar esse cara como string também, tá? E vamos implementar esses métodos. Novamente, nesse caso aqui, é o óbvio que aqui é aquilo que eu acabei de falar para vocês, tá? Então, eu vou colocar private, readOnly, a id como string, e o name aqui também.

**[04:11]** Aqui no meu construtor, o que eu vou fazer é dis id igual id e vou pegar um get id e vou pegar um get name aqui para mim. Então nada demais, vou ver se esse meu teste acaba passando agora. Passou como esperado. Mas eu quero pelo menos para a gente fazer eu quero, pelo menos, para a gente fazer uma validação simples aqui para a gente, apenas para a gente colocar. Então eu posso colocar, it deve lançar um erro se o nome for vazio. Então a gente pode apenas para não dizer que a gente não testou alguma coisa. Então eu posso colocar assim expect new user e aqui to throw error, e eu coloco o nome, ah, é to throw apenas né, esse cara tá deprecated e o nome, posso colocar aqui o nome o nome, o nome é obrigatório aqui pra mim.

**[05:08]** Então, essa é uma outra forma, né, mais short de eu conseguir rodar. Vou rodar meu teste, esse meu teste ele não vai passar, porque o nome não é obrigatório, tá? Então, se eu chegar agora aqui, né, e aqui no meu próprio construtor, nesse momento, eu posso fazer um ifzão aqui, bonitão, né? Então, if, se eu não tiver o nome, eu vou retornar meu erro, e esse cara aqui vai passar. E aqui, eu posso fazer exatamente a mesma coisa, caso o meu id seja em branco, seja vazio. Lançar um erro se o id for vazio.

**[05:54]** Então, vou passar um id vazio e eu vou colocar aqui um nome x aqui, né? Então, eu vou colocar João. Beleza? E aqui eu vou colocar o id. É obrigatório. Então eu vou rodar aqui meu caso. Ele vai falhar. E eu vou fazer esse meu cara passar agora aqui. Legal? Então eu vou rodar aqui. If not id Legal? Então, vou rodar aqui. If not ID, throw ID é obrigatório. Vou rodar esse cara aqui e os meus testes passaram novamente. Então, pessoal, perceba. É uma validação muito boba, mas aqui eu estou garantindo que esses caras funcionem.

**[06:42]** Uma outra coisa que eu poderia ter feito é ter validado tudo isso no mesmo teste. Depende muito da forma de como que você está trabalhando. Como essa é uma aplicação muito simples, a gente não está usando alguns patterns, sei lá, o notification pattern, que ele vai agregando todos os erros que vão colocando para ele não ficar dando throw toda hora. Então, depende muito do design do seu software. A gente está fazendo de uma forma todos os erros que vão colocando para ele não ficar dando throw toda hora, né? Então, depende muito do design ali do seu software. A gente está fazendo de uma forma simplificada, mas o mais importante aqui é mostrar que a gente está tendo, aqui nesse caso, cobertura nesses detalhes muito simples aqui do teste, somente para a gente ter usuário. Como eu disse, o meu foco aqui, total, principalmente aqui nesse projeto, é muito mais trabalhar com aquelas regras de negócio do que ficar nessa parte de usuário e coisas desse tipo, tá?

**[07:29]** Então, essa que era a ideia, então cobrimos de uma forma bem simples aqui o nosso user.

---

← [Possibilidade de refatorar sem medo](../m03-implementando-o-sistema-de-reserva/f410-m03-a06-possibilidade-de-refatorar-sem-medo.md) · [Iniciando com Property](../m03-implementando-o-sistema-de-reserva/f410-m03-a08-iniciando-com-property.md) →
