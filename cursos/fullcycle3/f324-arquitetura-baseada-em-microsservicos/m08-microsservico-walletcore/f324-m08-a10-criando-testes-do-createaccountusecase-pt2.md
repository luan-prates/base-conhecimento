---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Microsserviço WalletCore"
aula: 10
titulo: "Criando testes do CreateAccountUseCase pt2"
duracao: "03:00"
status: transcrita
conteudo_id: 9649
video_id: "2a2d67b6-38d9-4ad5-b0cc-345fb92479ee"
temas: []
---

# Criando testes do CreateAccountUseCase pt2

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Microsserviço WalletCore](f324-m08-microsservico-walletcore.md)

← [Criando testes do CreateAccountUseCase pt1](../m08-microsservico-walletcore/f324-m08-a09-criando-testes-do-createaccountusecase-pt1.md) · [Criando CreateTransactionUseCase](../m08-microsservico-walletcore/f324-m08-a11-criando-createtransactionusecase.md) →

## Transcrição

**[00:00]** Bom, pessoal, no vídeo anterior eu estava tomando um coro aqui e eu já percebi o que que aconteceu no final das contas, e isso aí é algo bem trivial no final das contas. O que acontece é o seguinte, quando a gente está criando uma nova conta, você vai perceber que eu estou, no final das contas aqui, dando um new account, passando o client, mas eu não tenho controle do ID que está sendo gerado nesse momento aqui, e eu não quero mocar isso no final das contas, esse account, eu poderia até fazer isso, mas eu não quero mocar. Então, nesse ponto aqui, o que que me resta no final das contas? Eu não consigo controlar o retorno desse id, account ID, porque no final das contas eu nem precisava criar esse account aqui, já que eu não consigo nem controlar o resultado da saída dele.

**[01:00]** Então o que que eu posso fazer aqui, simplesmente, eu removo o meu account, porque eu não precisava, e eu vou garantir que o meu output não é em branco, e depois se eu quisesse, eu poderia garantir que ele era um UUID válido, para ter certeza que o UUID foi gerado, eu poderia fazer, verificar assim, tipo, acerte a valid UUID, alguma coisa desse tipo, somente para verificar se o resultado que eu tive como ID é satisfatório. Vou dar um run aqui, e está ok, então a gente não precisa ir muito mais longe do que isso.

**[01:49]** O importante é que a gente tem certeza que o GET foi chamado, a gente tem certeza que o SAVE foi chamado, e a gente tem certeza que não retornou um erro, e que o output, ele realmente teve o seu resultado. Ou até melhor, eu posso colocar output.id não está em branco, e aqui ele não vai estar em branco mesmo, porque ele recebeu um ID aqui no final. Então, pessoal, o que acontece nesse momento, o mais bacana de tudo, é que nesse momento nós temos os nossos dois casos de uso, e a gente tem já esse momento agora aqui, onde se a gente criar conexões com banco de dados, e injetar esses adaptadores aqui, que compreendem essa interface, a gente consegue já trabalhar, por exemplo, com um banco de dados, tá?

**[02:45]** Então isso aí que é um ponto bacana. Legal? Próximo vídeo, a gente vai continuar nessa cenária aqui, mas para terminar o caso de uso de criar uma nova transação, que é o que nos importa nesse momento. Beleza? Um grande abraço, e é isso aí!

---

← [Criando testes do CreateAccountUseCase pt1](../m08-microsservico-walletcore/f324-m08-a09-criando-testes-do-createaccountusecase-pt1.md) · [Criando CreateTransactionUseCase](../m08-microsservico-walletcore/f324-m08-a11-criando-createtransactionusecase.md) →
