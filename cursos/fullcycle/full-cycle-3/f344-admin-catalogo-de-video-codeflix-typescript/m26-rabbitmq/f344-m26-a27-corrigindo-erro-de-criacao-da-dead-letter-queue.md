---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "RabbitMQ"
aula: 27
titulo: "Corrigindo erro de criação da dead letter queue"
duracao: "03:32"
status: transcrita
conteudo_id: 12200
video_id: "3c4f8acb-5cd8-4684-97ae-345bfcada5cc"
temas: []
---

# Corrigindo erro de criação da dead letter queue

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [RabbitMQ](f344-m26-rabbitmq.md)

← [Criando reprocessamento de mensagens com erro parte 2](../m26-rabbitmq/f344-m26-a26-criando-reprocessamento-de-mensagens-com-erro.md) · [Teste de unidade para o filter de reprocessamento de mensagens](../m26-rabbitmq/f344-m26-a28-teste-de-unidade-para-o-filter-de-reprocessamento.md) →

## Transcrição

**[00:00]** Salve, Deus! Beleza? Continuando a nossa saga aqui no nosso CodeFlix, assistindo o catálogo. Eu quero corrigir, nessa aula, aquele bug de gerar filas com um nome aleatório, que a biblioteca que integra com o NestJS está fazendo por causa da configuração da dead letter. Parece que ele não encontra o nome da fila e aí cria uma aleatória, mas cria também a que a gente determinou. Então, bora aqui para o VS Code. Eu fiz duas coisas aqui, pessoal. Eu fiz um teste com essa opção create queue if not exists, igual a falso, ou seja, para ele não criar a fila... Ele cria a fila se não existe, coloquei como falso.

**[00:48]** Esse comportamento aqui continua criando a minha fila normalmente, mas não cria aquelas outras lá. Mas também eu fiz aqui a criação de um serviço que, nesse caso, essa opção não funcionar, que normalmente eu faço nas minhas aplicações, na verdade, eu fazia antes, que é essa opção aqui de criar fila, ela até não existia antes na lib. Eu crio um serviço que é executado ali no momento que os módulos do Nest estão iniciando. Então, esse create deletes queue vai acabar pegando ali a conexão com a MQP Connection e eu faço a mesma estratégia que eu fiz lá nos testes. Eu crio um canal separado para poder forçar a conexão com esse canal e aí eu faço o que eu tenho que fazer.

**[01:35]** Então, eu pego aqui o canal, faço a sessão lá com a minha Exchange, apesar que a Exchange já vai existir aqui, não tem problema, ele não vai criar. Inclusive, a gente nem precisa passar essas duas opções aqui, pode ficar até mais simples, porque ele vai criar a durable para o padrão. Então, a gente cria a Exchange, cria a fila e faz a sessão dela de forma manual. E aí, se a gente quiser usar esse serviço, é só colocar ele junto aqui com o filter agora que está global também. Aí ele vai ser executado aqui uma vez. Então, até coloquei o comentário aqui sobre essa questão, porque às vezes a gente não sabe se a lib vai atrasar a conexão ou não.

**[02:30]** Então, é interessante forçar aqui uma conexão com o canal. Mas vamos fazer aqui um teste. Eu estou com a aplicação rodando, vou parar a aplicação. Aí eu tenho aqui só a minha fila morta. Agora eu reiniciei o Raptime Queue para ele excluir todas as filas. Tinha muita fila já criada. Exclui a minha... Inclusive, vou até excluir também a Exchange morta. E até a minha fila também. Vou excluir tudo. Então, ao rodar aqui... Ele criou a DLX, criou a nossa fila e também criou a Exchange topic aqui.

**[03:18]** Então, show de bola. Então, já temos esse comportamento corrigido e registrado aí na aula para que vocês possam corrigir também. E fica aqui uma outra alternativa. Vamos evoluir nossa saga. É isso aí. E até a próxima.

---

← [Criando reprocessamento de mensagens com erro parte 2](../m26-rabbitmq/f344-m26-a26-criando-reprocessamento-de-mensagens-com-erro.md) · [Teste de unidade para o filter de reprocessamento de mensagens](../m26-rabbitmq/f344-m26-a28-teste-de-unidade-para-o-filter-de-reprocessamento.md) →
