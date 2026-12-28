---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Streams"
aula: 23
titulo: "Configurações básicas dos Streams"
duracao: "03:53"
status: transcrita
conteudo_id: 16357
video_id: "7925caa2-6868-4661-93d1-11a9ffcf0237"
temas: []
---

# Configurações básicas dos Streams

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Streams](f418-m08-streams.md)

← [Consumindo mensagens nos Super Streams](../m08-streams/f418-m08-a22-consumindo-mensagens-nos-super-streams.md) · [Reprocessamentos com streams](../m08-streams/f418-m08-a24-reprocessamentos-com-streams.md) →

## Transcrição

**[00:00]** Nesta aula eu queria mostrar algumas configurações básicas que são importantes ao definir um string, que até o momento a gente está definindo com as configurações padrões. Nós podemos definir esses argumentos aqui que vão acabar afetando de como o string vai funcionar. Algumas configurações são parecidas com as filas coro. Nós temos o maxLengthBytes, que é o número máximo de armazenamento do string, que ele não deve ser limitado também, tem que tomar cuidado aqui porque ele pode acabar com o disco e depois ele não vai aceitar mais mensagens. O max-age define a política de retenção, então nós podemos colocar aqui mês, dia, ano, enfim, e tem esse D que significa o day, lá na documentação tem esses valores de unidade, então a política de retenção faz com que ele vá removendo mensagens que em tese vão colocar assim, expiraram, se elas passaram 7 dias, elas vão ser removidas, colocar assim, expiraram, se elas passaram sete dias, elas vão ser removidas, isso já é feito de forma automática.

**[01:15]** O initial cluster size é o quanto nós queremos replicar através dos nós do cluster, que por padrão é três, mas às vezes você pode ter quatro nós, cinco, seis, sete, enfim, então você pode querer fazer a replicação apenas em 3, então você coloca o valor ou outro valor que você queira o QE Leader Locator é idêntico a das filas quorum, então qual a estratégia para ele poder definir quem é o líder tudo isso aqui também vai para o SuperStream então esse balanceado que nós já vimos lá nas filas quorum, ele vai contar ali o nós que tem menos leaders. Ele vai pegar ali quem tem menos de mil e vai jogando para eles, caso contrário, aí ele pega aleatoriamente e faz a definição.

**[02:16]** aleatoriamente faz a definição. E tem o string maxSegmentSizeBytes, que são aqueles segmentos que nós já vimos muito durante esse capítulo. Por exemplo, eu tenho esse string aqui, ele tem um segmento. Então, ele vai ter um tamanho máximo, e aí ele é fechado. tem um tamanho máximo, e aí ele é fechado. Eu sei que não tem que ter mais escrito ali, e aí ele cria um novo segmento. Então, você pode definir o tamanho máximo. O padrão é 512 MB. Essas informações também, esses mais detalhes, estão na documentação. Então, é importante pensar, principalmente, tamanho, política de retenção, tamanho do seu cluster, às vezes está usando 3, deixa o padrão, o balanceado aqui é importante também, e o tamanho dos seus segmentos. E aqui tem um exemplo de como que fica o stream com essas configurações, aqui na parte de features tem uma sopa de letrinhas, esse limbll, e aqui nós temos as configurações, initial cluster size, tem o segment bytes, aqui o key relocate como foi definido, tem outras configurações que iriam aparecer aqui também, e lembrando que uma vez definido isso, é imutável, não tem como mudar, se precisar fazer mudança, aí tem que fazer transferência das mensagens desse stream para um outro stream, mas isso aí já é um outro assunto, mas nós temos que sempre lembrar disso.

**[03:36]** Faça a definição com bastante cuidado, porque depois isso pode te causar problemas. Então, é importante entender os fundamentos e o que você precisa para o seu contexto.

---

← [Consumindo mensagens nos Super Streams](../m08-streams/f418-m08-a22-consumindo-mensagens-nos-super-streams.md) · [Reprocessamentos com streams](../m08-streams/f418-m08-a24-reprocessamentos-com-streams.md) →
