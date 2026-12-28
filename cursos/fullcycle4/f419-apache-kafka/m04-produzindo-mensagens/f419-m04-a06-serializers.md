---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Apache Kafka"
modulo: "Produzindo mensagens"
aula: 6
titulo: "Serializers"
duracao: "07:00"
status: transcrita
conteudo_id: 17355
video_id: "a6456aa2-4ce5-4a24-a301-18b4fcb5354b"
temas: []
---

# Serializers

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Apache Kafka](../f419-apache-kafka.md) › [Produzindo mensagens](f419-m04-produzindo-mensagens.md)

← [Produtor Idempotente](../m04-produzindo-mensagens/f419-m04-a05-produtor-idempotente.md) · [Compression](../m04-produzindo-mensagens/f419-m04-a07-compression.md) →

## Transcrição

**[00:00]** Só nos exemplos que nós vimos até agora, nós estávamos produzindo mensagens muito simples. Então, nós pegávamos aqui, por exemplo, o i do nosso for, transformávamos para string e enviávamos. Então, bastava nós colocarmos aqui o tipo string. Acontece que as mensagens enviadas para o Kafka nada mais são do que um array binário. É isso que o Kafka enxerga, um array de bytes. Então, todas as mensagens precisam passar antes por um processo de serialização para serem enviadas. Quando nós utilizamos um tipo simples, como uma string, um valor inteiro, um array de bytes, nós não precisamos nos preocupar com essa serialização, porque o próprio produtor já seleciona um serializer, que já está pré-definido aqui, de acordo com o tipo.

**[00:47]** Mas, na vida real, nós vamos trabalhar com tipos muito mais complexos. Nós vamos criar as nossas próprias classes com várias propriedades, arrays, objetos alinhados e assim por diante. Então, nós precisamos nos preocupar em como serializar essas informações. A forma mais simples que nós temos, como você provavelmente já deve estar pensando aí, é nós serializarmos para JSON, por exemplo, que é um valor conhecido e é algo que nós costumamos fazer com uma certa frequência nas nossas aplicações e enviar como uma string. Então, nós enviamos aqui esse JSON stringificado, vamos dizer assim, E beleza, lá do lado do consumidor, nós lemos essa mensagem e fazemos a desterilização. É uma opção. Mas nós temos uma opção muito melhor que é trabalhar com o Schema Registry. Mas já é algo que nós precisamos nos aprofundar, é algo que demanda mais tempo, então nós teremos uma sessão exclusiva para Schema Registry. Uma terceira opção que nós temos é escrever o nosso próprio serializer. Então, nós vamos pegar essas informações e nós mesmos vamos transformar num array binário.

**[01:52]** essa opção não é uma opção muito comum porque é uma opção complexa como nós veremos e também é uma opção que a longo prazo com certeza vai dar muita dor de cabeça para manter a compatibilidade mas nós veremos o mesmo assim porque sei lá pode ser que você tem algum cenário em que você queira ir criar o seu próprio serializer. Mas geralmente não é algo muito comum, nunca vi isso, por exemplo, nas empresas em que eu trabalhei. Mas vamos lá. Então, eu criei aqui para exemplificar uma classe Customer, que é uma classe muito simples, somente com ID aqui. Esse ID é do tipo UUID, que ocupa 16 bytes. E nós temos aqui também o nosso nome, o nome do Customer, que ocupa um tamanho variável de memória, de espaço. Bom, nós precisamos, então, implementar uma nova classe que implemente esse ICerealizer para Customer, que é o nosso tipo de fato. E nós podemos pensar aqui em qualquer formato, mas eu pensei aqui no Array de Bytes da seguinte forma. Os primeiros 16 bytes serão sempre o ID daquele Customer.

**[02:57]** Os próximos 4 bytes serão o tamanho do nome daquele customer, já que o nome pode ter qualquer tamanho. Uma outra opção poderia ser manter aqui um tamanho fixo, por exemplo, 100 bytes, e aí você preencheria com valores, com espaços vazios, caso o nome tivesse menos de 100 bytes. É uma opção, mas eu estou colocando aqui dessa forma para manter esse nome aqui como sendo... um campo de tamanho variável. E depois nós de fato teremos o nosso próprio name aqui. E bom, esse ICerealizer, ele define o método serialize que nós precisamos implementar. Então nós verificamos primeiro se a informação que nós estamos recebendo é nula, já que nós podemos mandar uma mensagem com valor nulo para o Kafka.

**[03:45]** Em seguida, nós transformamos o id em um array de bytes e o nome também em um array de bytes. Nós, então, alocamos aqui o nosso array binário, onde nós definimos os 16 bytes para o id, os 4 para o tamanho do nome e depois o tamanho do nome de fato. nós então fazemos a cópia desses bytes aqui para dentro do nosso result. Primeiro o ID de bytes, depois o tamanho do nome e depois o nome de fato e retornamos result. Então, beleza. Para uma classe simples igual essa daqui com dois campos, ok, a gente consegue implementar, mas nós sabemos que tudo muda, né? Nós vamos precisar com certeza adicionar novos campos, é muito provável que nós precisemos adicionar. Pode chegar alguém e falar que agora nós precisamos mudar esse ID aqui para um inteiro. Então, manter um serializer desse jeito é algo bem complexo. Imagina fazer isso também para várias classes, porque nós com certeza vamos trabalhar com vários tópicos, com várias mensagens de tipos diferentes, então é algo que geralmente não compensa.

**[04:49]** mas que se você fizer funciona, tá? Então, nós vamos aqui rodar só para nós vermos isso na prática, mas é claro que primeiro nós precisamos alterar o nosso programa, porque agora nós estamos trabalhando com um tipo complexo, nós estamos trabalhando com um tipo customer... Deixa eu só importar aqui, beleza. Agora nós precisamos aqui setar o value serializer. Então, nós passamos a instância de CustomerSerializer. Nós precisamos agora mudar aqui o tipo da nossa mensagem para um message de Customer e nós, inclusive, poderíamos também criar um serializer para a chave, tá? Então, tanto a chave quanto a própria mensagem são valores binários e, portanto, nós precisamos de um serializer. Portanto, você poderia ter um valor complexo para a chave, mas você teria que criar um serializer também para ela. No caso, nós estamos aqui utilizando uma chave nula.

**[05:41]** Nós iremos então aqui, em Value, agora criar um newCustomer, e aqui em Id, eu vou setar um Guide, newGuide, vou criar aqui o novo e o Id, e o Name vai ser esse daqui mesmo sugerido pelo Copilot, tá? Customer com um número incremental. E é isso, tá? Eu acho que nós não precisamos aqui fazer mais nada. O nome do nosso tópico seria Laser Test, que será criado quando nós executarmos, então vamos rodar a aplicação para ver se funciona. Vamos aguardar. Beleza, as mensagens estão sendo produzidas. Então, eu vou interromper aqui a produção e nós vamos dar uma olhada aqui no Kafka. Vamos ver se o tópico já foi criado. Eu vou dar um refresh aqui. Então, não foi porque...

**[06:29]** Eu acho que esse cath agora sim. O cath batch estava com certo delay. Vamos dar uma olhada aqui em messages e temos aqui as mensagens. Observe que nós não conseguimos aqui verificar o valor, porque nós estamos enviando em binário, mas no final nós temos aqui o nome do customer, que é do tipo string, então nós conseguimos visualizar. então dessa forma é que nós criamos os nossos serializers e é claro que nós depois quando nós formos consumir essas mensagens nós precisamos de serializar mas nós veremos isso na nossa próxima sessão

---

← [Produtor Idempotente](../m04-produzindo-mensagens/f419-m04-a05-produtor-idempotente.md) · [Compression](../m04-produzindo-mensagens/f419-m04-a07-compression.md) →
