---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Streams"
aula: 12
titulo: "Dicas para re-rodar os exemplos Java mais rapidamente"
duracao: "04:06"
status: transcrita
conteudo_id: 16106
video_id: "a96ec52e-a772-44df-962d-52f8a5bc93d6"
temas: []
---

# Dicas para re-rodar os exemplos Java mais rapidamente

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Streams](f418-m08-streams.md)

← [Publicando mensagens](../m08-streams/f418-m08-a11-publicando-mensagens.md) · [Consumindo mensagens](../m08-streams/f418-m08-a13-consumindo-mensagens.md) →

## Transcrição

**[00:00]** Nesta aula eu quero mostrar uma dica para que a gente possa ser mais produtivo ao rodar os exemplos. Uma vez que é necessário toda hora ficar rodando o comando para poder rodar a aplicação, isso se torna contraproducente. Então nós podemos usar o próprio NodeMon com o Node para poder fazer o watch e recarregar o comando. Inclusive eu acho interessante o NodeMon, que é usado em vários outros stacks que não é Node. Eu já vi ele usado com Python, com Glowlang, com o próprio Java. Porque ele pode assistir qualquer tipo de arquivo e recarregar ali a aplicação. Então eu criei aqui um package.json, uma vez que a gente tem aqui dentro já do Dockerfile o Node. E eu acabei acrescentando também o npm, para que a gente possa rodar aqui o comando npm run dev. Aí fica fácil, depois podemos passar ali o parâmetro que é necessário.

**[00:59]** Então aqui ele vai assistir a pasta app, uma vez que eu estou dentro de 18 stream, ele vai assistir essa pasta app, uma vez que eu estou dentro de 18 stream, ele vai assistir essa pasta verificando qualquer arquivo com a extensão .java dentro dela. Aí toda vez que ele encontrar uma modificação, ele vai lá e executa, faz aqui o exec do gradle w run. Então, nesse caso, como eu tenho aqui o npm, é necessário lá fazer o docker compose-f, apontando para o docker compose.streams.eml up-d-build, para ele poder fazer toda a atualização. No meu caso, como eu estou aqui com o dev container, então basta fazer o rebuild, que ele vai montar a nova imagem e o novo container.

**[01:47]** E no caso a primeira execução com GradleW vai ser mais lenta justamente porque ele vai baixar as bibliotecas, todo o ambiente necessário, baixar a biblioteca do OptimQ e depois fazer a execução. Então vamos aguardar aqui que eu acredito que ele não vá demorar muito tempo, ele já está aqui na fase, na verdade, de nos dar acesso. Show de bola! Então, o que nós vamos fazer? Entrar na pasta source, 18 streams, e aí executar o pnpm vandeville. Ele vai executar aquele comando lá, aí aqui ele vai fazer a preparação inicial, ele está baixando aqui o arquivo do Gradle. E depois será mais rápido.

**[02:40]** Ele já vai terminar. Ele está falando aqui que os subsequentes builds serão mais rápidos aí ele vai mostrar lá o Hello World porque ele vai acabar executando a classe que está default que é o app.java mostrou o Hello World então se eu chegar em qualquer arquivo, na verdade não interessa qual, e salvar, ela vai recarregar de novo. Pronto, então, bem melhor. para poder passar a opção que nós queremos. Então é "-p mainClass="org.example.producerApplication".

**[03:40]** A message é enviada, então agora fica fácil, né? É só dar um salvar ali e ele já vai executando de novo. Eu nem sei quantas vezes isso aqui já foi executado, mas tem pelo menos, eu executei duas agora, tinha sete que eu tinha lembrado antes, então pronto, aqui já fica bem mais fácil. Então, se você quiser continuar executando da forma convencional, tudo bem, mas isso aqui se torna bem mais fácil até mesmo para poder encher o stream de mensagens.

---

← [Publicando mensagens](../m08-streams/f418-m08-a11-publicando-mensagens.md) · [Consumindo mensagens](../m08-streams/f418-m08-a13-consumindo-mensagens.md) →
