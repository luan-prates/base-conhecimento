---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "RabbitMQ"
aula: 10
titulo: "Bônus criar exchange e queue e fazer o bind automaticamente"
duracao: "02:21"
status: transcrita
conteudo_id: 9362
video_id: "d6cdbbd5-05ba-4e89-9d95-fc397b1b1c9e"
temas: []
---

# Bônus criar exchange e queue e fazer o bind automaticamente

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [RabbitMQ](f338-m37-rabbitmq.md)

← [Enviar mensagem para exchange](../m37-rabbitmq/f338-m37-a09-enviar-mensagem-para-exchange.md) · [Criar consumer](../m37-rabbitmq/f338-m37-a11-criar-consumer.md) →

## Transcrição

**[00:00]** Agora, pegue essa aula aqui como bônus, que é o seguinte, vou copiar algo aqui, algo que normalmente eu não fiz durante o curso, mas nesse caso aqui eu vou fazer só para mostrar algo que é uma alternativa interessante, é o seguinte, um exemplo do próprio código lá daquelas demos que ele dá, esse package aqui, então eu vou vir aqui dentro do producer e vou colar aqui só para mostrar, vou ver aqui, aqui para freeload e já explico. O que que a gente está fazendo aqui, a gente está criando, nós estamos primeiramente declarando a nossa Kiwi, então a gente está criando a Kiwi caso ela não exista, qual que vai ser a Kiwi? Então você manda criar aqui uma Kiwi, você chama o nosso metaproducer e manda criar uma Kiwi chamada abacaxi dourado, você vai criar essa Kiwi com esse nome, veja as outras opções que ele tem aqui, passivo, dourado, exclusivo, auto-delete, então tem todas as opções que eu já falei disso, e aqui está declarando qual que é a extinct, nesse caso aqui a gente está testando, setando, eu podia chamar esse cara aqui até de producer direct, mas eu poderia também receber esse cara aqui, esse tipo, que é o nosso producer, através de um parâmetro, poderia, aí para ficar mais coerente, esse nome aqui seria até mais interessante colocar producer direct ou receber esse aqui via parâmetro, enfim, tem aqui as outras opções, então veja, criei a nossa Kiwi, criei o nox exchange, agora aqui eu estou usando o bind, veja aquele processo que eu falei, que lá a gente fez manualmente lá no início, aqui agora, desse jeito aqui, a gente está usando o bind, então criei a fila, ou seja, criei a exchange, criei a fila e bindei os dois, liguei um com o outro, e aqui é o restante que a gente já sabe, então passo agora a criar a nossa message, pego o payload ali, simplesmente faço o JSON code, aqui simplesmente mando um DRIVE MULT

**[01:43]** do tipo assistente e publico, exatamente como a gente já viu no final, close connection, ou seja, close channel e close connection, só isso e nada mais, então você pode testar isso aqui, vale essa ressalva sobre esse tipo, dessa exchange, aí você pode criar a exchange aí de forma personalizada, às vezes você quer criar uma exchange final, pode criar. Enfim, então com isso, a gente tem essa dinâmica aqui interessante, onde você pode criar um producer, onde ele cria a tua exchange, ele cria a Kiwi e faz o bind de um com o outro, então é isso aí e bora para a nossa próxima aula.

---

← [Enviar mensagem para exchange](../m37-rabbitmq/f338-m37-a09-enviar-mensagem-para-exchange.md) · [Criar consumer](../m37-rabbitmq/f338-m37-a11-criar-consumer.md) →
