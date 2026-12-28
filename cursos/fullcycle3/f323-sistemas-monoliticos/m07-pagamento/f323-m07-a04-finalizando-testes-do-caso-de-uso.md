---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Pagamento"
aula: 4
titulo: "Finalizando testes do caso de uso"
duracao: "05:52"
status: transcrita
conteudo_id: 8746
video_id: "8fb18c0c-a639-4a04-85f6-d6417f32f4f7"
temas: []
---

# Finalizando testes do caso de uso

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Pagamento](f323-m07-pagamento.md)

← [Desenvolvendo UseCase de ProcessPayment](../m07-pagamento/f323-m07-a03-desenvolvendo-usecase-de-processpayment.md) · [Criando repositório de Transaction](../m07-pagamento/f323-m07-a05-criando-repositorio-de-transaction.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora eu só quero terminar e ajustar algumas coisas referentes a esses nossos testes do nosso use case. Como a gente tinha visto e eu tinha colocado ali para vocês, a gente estava retornando esse transaction.status para garantir que o valor que está vindo aqui, no final das contas, seja realmente o que está trabalhando. Agora você deve estar se perguntando, Wesley, mas o resultado desse persist transaction aqui também não deveria ser o valor correto? Sim, ele poderia sim ser o valor correto, mas para isso a gente tem que testar de uma forma, inclusive, adequada nesse ponto. Olha só que interessante. Se você olhar aqui, esse nosso transaction, a gente só criou o nosso objeto. Então, se a gente criou só esse nosso objeto, o valor dele, nesse momento, ele é pending realmente. Então, quando eu estou executando esse cara, a gente está passando um valor como pending. Então, isso aí é um ponto importante na hora que a gente vai conseguir pensar, inclusive, nesse ponto. Então, uma forma de conseguir fazer com que eu consiga colocar o meu persist transaction aqui, no final das contas, é o que? Forçar o meu status aqui como approved, por exemplo. E quando eu forço o meu status como approved, mesmo que eu deixe aqui colocado em tese agora aqui, quando eu rodar, ele teria que passar o meu teste aqui também. Legal? Então, isso é um ponto que é importante que eu não

**[01:43]** posso deixar de falar. A gente pode trabalhar, não estaria errado a gente colocar o transaction aqui como eu tinha deixado, mas somente para lembrar você que na hora que a gente está criando essa transação, ela já está criando a transação como pendente. Agora, uma outra coisa que eu preciso fazer aqui, eu não posso deixar de fazer, é o que? Eu preciso declinar uma transação. E para eu declinar essa minha transação, o que eu preciso? Eu preciso ter os nossos... Deixa eu só acertar aqui uma coisa. Deixa eu ver uma coisa aqui. O que eu preciso fazer aqui nesse caso, é passar um valor menor que 100. Legal? E o que vai acontecer? Na hora que eu passar esse valor menor que 100 aqui no meu input, você vai ver que a gente vai ter um problema nesse momento, porque ele vai retornar como aprovado, principalmente pelo fato de que o nosso MOC está trazendo com outro valor. Então, deixa eu copiar esse cara aqui e trazer aqui. Você vai ver que esse cara vai falhar. Aqui para a gente... Ah, escapou um, né? Esse cara, ele vai ter que falhar numa coisa. Aqui, ó.

**[03:10]** Aqui vai ter que ser declined. E quando eu botar o declined aqui, o amount tem que ser 50 aqui para a gente. Então, quando eu botar aqui declined, amount 50, a gente vai ter que, no final das contas, ter essa parada negada. Por que a gente tem esse cara negado? Porque ele está pegando desse MOC aqui, dessa transação aqui. E uma vez que eu criei esse cara dessa forma, aí não tem jeito. Wesley, como que eu resolvo essa situação? Olha, honestamente, a melhor forma de você fazer é ter realmente um MOC trazendo o comportamento que você está esperando. Depois, você pode sentar e organizar melhor seu código, comotizar para ficar um pouco melhor. Nesse caso aqui, o que eu vou fazer? Eu vou colocar esse camarada dessa forma aqui. Transaction true e MOC repository declined. Entendeu? E aqui eu vou colocar o transaction true. Aqui eu vou colocar declined. E o valor, o amount, eu vou passar como 50.

**[04:24]** E aí, na hora de eu passar esse cara aqui, eu vou passar o meu MOC que está declinando a minha transação. Legal? Então, eu vou dar um enter aqui para a gente. Vamos ver aonde que ele está dando ruim. Ele está dando ruim no created at, que ele está gerando. Vamos ver só uma coisa aqui. Result, payment repository. Ah, ele está pegando o transaction created at. É esse transaction 2 e esse também é transaction 2. Legal? Vamos rodar, vamos ver se vai. Passou aqui para a gente. Então, galera, uma coisa que é importante você perceber. Quando a gente rodou esse transaction aqui, é aqui que muda o jogo do nosso caso de uso, no final das contas, esse process. Porque esse process está mudando o nosso status de pending para um outro valor que está rodando uma regra de negócio dentro da nossa entidade. E a gente está conseguindo ver esse comportamento pelos testes de unidade.

**[05:39]** Então, isso aqui é importante para a gente colocar. Bacana? Pessoal, eu acho que deu para finalizar realmente tudo, de forma geral, o nosso caso de uso. Então, vamos que vamos.

---

← [Desenvolvendo UseCase de ProcessPayment](../m07-pagamento/f323-m07-a03-desenvolvendo-usecase-de-processpayment.md) · [Criando repositório de Transaction](../m07-pagamento/f323-m07-a05-criando-repositorio-de-transaction.md) →
