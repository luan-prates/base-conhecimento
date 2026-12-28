---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Ajustando arquitetura"
aula: 8
titulo: "Implementando webserver"
duracao: "05:05"
status: transcrita
conteudo_id: 10548
video_id: "1bbe2fd7-5da5-40e4-ba12-ea51c4f7512b"
temas: []
---

# Implementando webserver

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Ajustando arquitetura](f325-m04-ajustando-arquitetura.md)

← [Criando handlers de account e transaction](../m04-ajustando-arquitetura/f325-m04-a07-criando-handlers-de-account-e-transaction.md) · [Finalizando webserver](../m04-ajustando-arquitetura/f325-m04-a09-finalizando-webserver.md) →

## Transcrição

**[00:00]** Bom pessoal, agora que a gente tem os nossos handlers, a gente tem que dar um jeito de estartar o nosso webserver. O seguinte, o Go tem uma biblioteca padrão para trabalhar com webserver, mas a gente vai utilizar um roteador bem completo, que a gente consegue trabalhar com rotas e um monte de coisas interessantes, que é chamado de XI. Então o que eu vou fazer aqui? Eu vou criar aqui dentro uma pasta chamada de webserver, dentro de webserver eu vou criar aqui para mim um arquivo chamado de webserver.go, esse webserver.go, o que ele vai ser? Ele vai ter um tipo chamado webserver, que vai ser uma struct, que ele vai receber um roteador, que vai ser do tipo XI.router, aqui para a gente, a gente tem que importar esse cara aqui, legal?

**[00:57]** Ele vai ter os handlers, ou seja, todos os caras que a gente vai registrar, então a gente vai registrar com chave string, e aquele handler que é aquela função naquele nosso padrão que a gente colocou, e a porta do nosso webserver, webserver.port, que vai ser uma string aqui para a gente, legal? Por que que ele está bravo aqui comigo, route type, por que que ele está bravo? Type webserver struct, router, XI router, handlers, vai ser um map de string, retornando um HTTP random func, ah, FHTTP é minúsculo, aí show!

**[01:46]** E aqui eu vou dar um go mod type, para ele baixar o nosso roteador, que é o XI, aqui para a gente, legal? Então agora ele já está bonzinho aqui para a gente, e agora o que que eu vou fazer? Eu vou criar um novo webserver aqui, com aquela função new webserver, onde eu passo o roteador, passo os meus handlers, e passo esse cara aqui. Agora uma coisa que a gente vai precisar fazer é adicionar novos handlers, ou seja, eu quero adicionar o account creator, eu quero adicionar o create transaction, eu quero criar o create account, então para isso eu vou criar um método super simples aqui, eu vou criar um método assim, webserver, add, handler aqui para a gente, onde eu vou passar o caminho, que a gente vai querer, e o handler aqui, HTTP.handler.func, aqui para a gente, e aqui eu vou fazer assim, perceba que eu estou adicionando uma lista de handlers, com o nome dele que vai ser o path, e com a função que a gente criou, que a gente criou tipo assim, essa função aqui, perceba que ela segue essa assinatura que a gente acabou de colocar aqui dentro.

**[03:12]** Legal? E depois disso, caso a gente queira, a gente pode inicializar o nosso webserver, como? Dessa forma aqui, func s webserver start, e aqui eu vou colocar s.router.use, eu vou pedir para ele usar um middleware de log, middleware logger, que é do próprio X, e agora eu vou fazer um loop, para cada handler que eu coloquei, eu vou registrar, legal? Então eu vou colocar assim, for path e handler, e agora eu vou registrar esse cara aqui, todos como post, legal?

**[04:07]** Lá no meu X, e agora eu simplesmente vou iniciar o meu servidor, com a porta e o roteador que é o meu X. Então com isso aqui galera, mesmo que você não entenda 100% de Go, e não entenda todos os detalhes, a nossa ideia aqui é colocar todos os caminhos que a gente vai registrar, fazer um loop para ele registrar todos esses caminhos, e depois subir o nosso webserver. Com isso aqui, o middleware a gente não importou, vamos importar, com isso aqui galera, a gente já tem um webserver que fica no mínimo organizado, para que nesse nosso arquivo main.go, a gente não tenha que implementar tudo aí dentro, entendeu?

**[04:56]** Então pelo menos fica um pouquinho mais organizado. Beleza? No próximo vídeo, a gente vai voltar nessa implementação do main.go. Vamos nessa!

---

← [Criando handlers de account e transaction](../m04-ajustando-arquitetura/f325-m04-a07-criando-handlers-de-account-e-transaction.md) · [Finalizando webserver](../m04-ajustando-arquitetura/f325-m04-a09-finalizando-webserver.md) →
