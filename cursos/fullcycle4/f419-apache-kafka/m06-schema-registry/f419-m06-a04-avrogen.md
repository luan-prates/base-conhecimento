---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Apache Kafka"
modulo: "Schema Registry"
aula: 4
titulo: "AvroGen"
duracao: "04:01"
status: transcrita
conteudo_id: 17499
video_id: "00476422-79a3-4db3-a177-4f3866196734"
temas: []
---

# AvroGen

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Apache Kafka](../f419-apache-kafka.md) › [Schema Registry](f419-m06-schema-registry.md)

← [Avro](../m06-schema-registry/f419-m06-a03-avro.md) · [Produzindo no formato Avro + Schema Registry](../m06-schema-registry/f419-m06-a05-produzindo-no-formato-avro-schema-registry.md) →

## Transcrição

**[00:00]** Pessoal, acabei de criar aqui um novo diretório na nossa solution. Aqui dentro nós temos dois projetos, um consumer e um producer. O código desses dois projetos aqui eu peguei de algum dos outros exemplos, então vocês podem dar uma conferida, não tem nada de novo. Agora, aqui dentro do Producer, eu criei um diretório Avro e aqui dentro eu coloquei o arquivo WaterCreated.avsc. Então, os arquivos .avsc servem para nós armazenarmos os esquemas em Avro. Observe que aqui nós temos justamente aquele esquema que eu mostrei na aula anterior do WaterCreated. Eu só alterei aqui a namespace, coloquei uma namespace menor, mas os campos permanecem os mesmos. E, bom, você pode colocar este arquivo em qualquer diretório do seu projeto. É interessante que ele esteja no seu projeto para que você versione, para que você mantenha o histórico de evolução desse esquema. E, a partir dele, nós conseguimos gerar uma representação desse mesmo esquema na nossa linguagem. Então, nós vamos precisar criar uma classe aqui que represente esse order created, Aqui em C Sharp, se você estiver trabalhando com Java, você vai precisar criar em Java, Python em Python e assim por diante. E para isso nós temos uma ferramenta, então o Avro disponibiliza uma ferramenta que permite fazer essa transposição. Claro, cada linguagem vai ter sua sua ferramenta correspondente. Aqui em .NET nós temos a Apache Avrotools.

**[01:27]** Então, vou abrir aqui o terminal e vou instalar. Eu estou instalando aqui de forma global para que fique disponível para qualquer projeto, mas você vai procurar aí, vai dar uma pesquisada e verificar como você instala essa AvroTools para a sua linguagem. Além disso, nós vamos precisar também instalar aqui um novo Package no nosso projeto para que a gente consiga trabalhar com essa classe gerada, tá? Porque essa classe, ela possui referências a esse projeto. Então, nós precisamos ter aqui o Apache Avro instalado. Agora sim nós podemos partir para a geração do Avro, então nós temos aqui o Avrogen, nós passamos o parâmetro "-s", que é o diretório, ou melhor dizendo, o caminho do arquivo onde nós temos o nosso esquema, e depois nós passamos em qual diretório nós queremos que aquele arquivo seja criado. Aqui no caso eu vou colocar na própria raiz do projeto.

**[02:19]** E beleza, já rodou aqui, é bem rápido. Nós temos aqui agora um novo diretório events, dentro dele orders e dentro order created. Essa estrutura de diretórios aqui, ela segue a namespace que nós definimos, tá? Mas você poderia também adicionar aqui um parâmetro no comando avrogen para que ele não gere nesse diretório, tá? Para que ele não gere esses diretórios alinhados. Mas é mais comum nós seguirmos aqui a nossa namespace, tá? Então, o arquivo gerado foi o arquivo WaterCreated, ele é gerado com o próprio nome do nosso tipo, do nosso record aqui. E nós temos aqui dentro, primeiro, o schema. Então, ele embeda o schema dentro da própria classe. Temos aqui todo o schema e nós temos também todas as propriedades, todos os campos definidos no nosso schema. OrderId, CustomerId, Amount, Nodes e Currency.

**[03:09]** Essas propriedades aqui são privadas, porém eles põem também propriedades públicas para que a gente consiga interagir com essas propriedades. Então, para nós produzirmos a nossa mensagem, basta nós criarmos uma instância de OrderCreated e, beleza, nós enviamos essa instância. E quando nós vamos consumir também os eventos do tipo OrderCreated, basta nós fazermos a desrealização desse... da mensagem para um objeto do tipo order created. Portanto, nós vamos ter esses arquivos dentro do nosso produtor, mas também dentro do nosso consumidor. Então, não muda nada. Podemos aqui copiar e colar. Eu só preciso instalar aqui no meu consumidor a mesma lib, essa do Apache Avro. Então, nós vamos ter ali o nosso Avro nos dois projetos. Beleza?

---

← [Avro](../m06-schema-registry/f419-m06-a03-avro.md) · [Produzindo no formato Avro + Schema Registry](../m06-schema-registry/f419-m06-a05-produzindo-no-formato-avro-schema-registry.md) →
