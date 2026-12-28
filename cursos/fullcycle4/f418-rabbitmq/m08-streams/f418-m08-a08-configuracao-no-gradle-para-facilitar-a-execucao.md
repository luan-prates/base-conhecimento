---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Streams"
aula: 8
titulo: "Configuração no Gradle para facilitar a execução dos arquivos"
duracao: "02:26"
status: transcrita
conteudo_id: 16102
video_id: "e7fc5674-643d-4ff0-afe0-d41ad3518f47"
temas: []
---

# Configuração no Gradle para facilitar a execução dos arquivos

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Streams](f418-m08-streams.md)

← [Preparando ambiente para Streams](../m08-streams/f418-m08-a07-preparando-ambiente-para-streams.md) · [Declaração do Stream](../m08-streams/f418-m08-a09-declaracao-do-stream.md) →

## Transcrição

**[00:00]** Nesta aula eu quero mostrar uma pequena configuração com o Gradle, porque na última aula, como nós fizemos aqui o ponto GradleW para poder fazer as execuções run, ele aponta para a classe padrão que está aqui. Isso vai inviabilizar para que nós tenhamos vários exemplos, nós possamos executar várias classes. O Java funciona dessa forma, ele tem que ter alguma classe com um método estático chamado main recebendo argumentos e aí você inicia a sua aplicação. Então aqui nesse build.gradle que a gente configura as dependências, é como se ele fosse o package.json do Node. Aqui embaixo tem o main class, não adianta ficar mudando ele, porque senão vai ser contraproducente. Então aqui eu vou adicionar exatamente na verdade eu vou nem digitar, eu vou pegar a linha correta. Eu vou avaliar se tem uma opção chamada de main class, que vai ser essa classe utilizada, caso contrário pode ser o app ou pode ser qualquer outra classe.

**[01:09]** Então, isso não muda o comportamento que nós já temos, ele mostrou aqui o hello world xpto é um detalhe do java que o nome aqui do arquivo tem que ser o mesmo nome da classe a convenção até aí ela está pedindo para eu modificar aqui agora eu vou passar aqui a opção menos menos p ou melhor, menos menos não, só menos, p main class igual a org.example.appxpto.

**[01:58]** Aí pronto. Então agora fica fácil. Então lembre-se sempre desse pp main class", igual à classe ali. Agora nós temos liberdade para poder... porque em algum momento a gente vai rodar produtor, aí consumidor de um lado, eu quero rodar várias classes diferentes. Tem outras maneiras de fazer isso, mas eu gosto bastante dessa aqui por deixar ela bem flexível, porque você delimita a classe que você quer rodar desde que ela tenha esse main aqui.

---

← [Preparando ambiente para Streams](../m08-streams/f418-m08-a07-preparando-ambiente-para-streams.md) · [Declaração do Stream](../m08-streams/f418-m08-a09-declaracao-do-stream.md) →
