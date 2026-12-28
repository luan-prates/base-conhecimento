---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Ajustando arquitetura"
aula: 9
titulo: "Finalizando webserver"
duracao: "02:50"
status: transcrita
conteudo_id: 10549
video_id: "03e8378c-ec10-4995-8e82-e6b754c49375"
temas: []
---

# Finalizando webserver

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Ajustando arquitetura](f325-m04-ajustando-arquitetura.md)

← [Implementando webserver](../m04-ajustando-arquitetura/f325-m04-a08-implementando-webserver.md) · [Criando registros iniciais](../m04-ajustando-arquitetura/f325-m04-a10-criando-registros-iniciais.md) →

## Transcrição

**[00:00]** Agora, meu povo, a gente vai botar o nosso webserver para funcionar, tá? Porém a única coisa que eu quero dar como exemplo de uma coisa é o seguinte, eu posso criar aqui o meu webserver, dois pontos, igual ao webserver.newwebserver. Porém aqui, quando eu dei um newwebserver, o nosso querido amigo copilot fez um preenchimento muito grande aqui que eu não queria, por quê? Porque eu só quero poder passar a porta, por quê? Porque aqui eu já quero passar um x.newrouter, o handlers aqui eu vou pedir para ele criar em branco um map do nosso handler func aqui.

**[00:45]** Então o que acontece aqui? Toda vez que eu dou um newwebserver, eu vou simplesmente passar aqui a porta 3000, legal? E a partir de agora eu vou poder adicionar meus handlers. Então o que eu vou fazer? Eu vou definir o meu handler aqui, client handler, dois pontos, igual ao webs.newclienthandler, onde eu vou passar o meu use case aqui para dentro, legal? E agora eu vou adicionar esse handler no meu webserver, tá? Deixa eu fazer isso com todos aqui primeiro. E agora eu vou adicionar esse cara no meu webserver. Então vai ficar, barra clients, webserver, add handler, barra clients, onde eu dou um create client, barra accounts e o nosso transaction.

**[01:42]** E agora a gente tem o nosso webserver aqui, bonitão. E por último eu vou dar meu webserver start. E agora pessoal, finalmente eu tenho o meu webserver no ar. Porém a gente tem as nossas ressalvas ainda aqui. A gente não criou as tabelas do banco de dados e a gente não criou o handler do nosso evento quando uma transação for criada, tá? Então isso a gente vai ter que ajustar. De qualquer forma, vamos tentar subir essa parada aqui para ver se vai. Vou dar aqui um cmd, wallet core, go run main.go. Aparentemente a gente não teve nenhum erro. Então provavelmente está rodando o nosso webserver agora, beleza?

**[02:34]** Então no próximo vídeo, o que eu quero fazer? Eu quero criar as tabelas do banco de dados e eu quero fazer um arquivo HTTP só para a gente poder fazer testes nos endpoints que a gente está querendo. Beleza? Um grande abraço e até o nosso próximo vídeo.

---

← [Implementando webserver](../m04-ajustando-arquitetura/f325-m04-a08-implementando-webserver.md) · [Criando registros iniciais](../m04-ajustando-arquitetura/f325-m04-a10-criando-registros-iniciais.md) →
