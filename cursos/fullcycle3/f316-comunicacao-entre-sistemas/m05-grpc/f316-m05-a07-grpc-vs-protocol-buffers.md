---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Comunicação entre sistemas"
modulo: "gRPC"
aula: 7
titulo: "gRPC vs Protocol Buffers"
duracao: "05:31"
status: transcrita
conteudo_id: 9937
video_id: "851a4bb3-d445-4578-a144-77b66d2ebfa6"
temas: []
---

# gRPC vs Protocol Buffers

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Comunicação entre sistemas](../f316-comunicacao-entre-sistemas.md) › [gRPC](f316-m05-grpc.md)

← [REST vs gRPC](../m05-grpc/f316-m05-a06-rest-vs-grpc.md) · [Instalando compilador e plugins](../m05-grpc/f316-m05-a08-instalando-compilador-e-plugins.md) →

## Transcrição

**[00:00]** Bom pessoal, somente agora pra gente ir se adequando, se acostumando com tudo isso, esse aqui é o site do GRPC, grpc.io. Uma curiosidade, como o GRPC foi criado no Google, muita gente pensa que o GRPC, o G aqui é de Google, mas dizem que os criadores falaram que o G é simplesmente um G e não tem nada a ver com o Google, mas é um rumor que sempre tem por aí, legal? Então como eu falei pra vocês, a High Performance Open Source Universal RPC Framework, legal? E aqui ele já traz alguns exemplos aqui pra você começar, eu super, mas super recomendo que você leia esse site, você vai conseguir entender como é que todas essas coisas funcionam, legal?

**[00:49]** E aqui ó, a gente tem a opção de como que a gente começa, e aqui a gente tem as principais linguagens aqui, eu vou clicar aqui na linguagem Go e agora tem o manual de você começar com tudo isso. Agora uma coisa super importante que você vai entender aqui é o seguinte, esse aqui é o manual, é a documentação do GRPC, legal? Por outro lado, o que que você vai ter que entender? Você vai ter que se ligar que além de você ter que trabalhar com o GRPC de forma geral, o GRPC ele é totalmente dependente do que? Do protobuf, então você também tem que entender um pouco mais sobre o protocol buffers, tá?

**[01:35]** Aqui ele explica como é que você instala e tudo mais, a gente vai falar sobre isso, legal? Mas o mais importante é que você consiga entender, aqui ó, protocol buffers, aqui ó protocol buffers, developers.google.com barra protocol buffers, tá? Recomendo que você navegue por esse site, ele tem algumas linguagens aqui, tem inclusive em português, e o lance é o seguinte, tá? Protocol buffers are language neutral, platform neutral, extensible mechanism for serializing structured data, tá? Então aqui ele acaba mostrando pra gente como que você consegue trabalhar com protocol buffers.

**[02:24]** Agora tem uma coisa bem interessante aqui se você perceber, o protocol buffers ele pode ser utilizado de forma totalmente independente do GRPC, sacou o que eu estou dizendo? Então olha só que interessante como o exemplo que ele dá aqui, tá? Ele fala que tem uma mensagem que é chamada de person, onde tem esses dados que são opcionais no formato string, int32 e string que é o e-mail. Aí com isso ele pode criar uma person, falar o id, o name e o e-mail, dar um build e falar que o resultado disso ele é um file output string. O que isso significa aqui galera? Que ele vai pegar todas as informações que foram setadas e empacotar e vai gerar um binário, legal?

**[03:10]** E aqui ele vai dar um parse from a string aqui, o que significa? Ele vai pegar esse dado, vai conseguir ler e vai serializar pra eu conseguir ter os dados de volta. Essa que é a ideia do protocol buffers, tá? Então ele é uma forma de você conseguir trabalhar a serializar os dados de uma forma muito menor. Recomendo que você veja o guia do protocol buffers, como você pode perceber a gente tem aqui a versão 2 e a versão 3, com o gRPC a gente sempre vai trabalhar na versão 3, ok? E um ponto importante pra você se ligar, ele tem aqui o style guide. Esse style guide é super interessante pra você entender como que você é recomendado você trabalhar.

**[03:57]** Por exemplo, 80 caracteres, indentar com dois espaços, double quotes, trabalhar com snake case, dessa forma aqui, e aqui ele vai começar a mostrar a sintaxe, tá? Então nós temos aqui a mensagem, ele tá dando os exemplos, então eu recomendo mais do que eu recomendo você utilizar. Dá pra você trabalhar com repeated, dá pra você trabalhar com enums, dá pra você criar servers, services, RPC, que é o que a gente vai fazer, tá? Então tem bastante coisa aqui, eu recomendo, tá? Eu não vou ficar lendo isso aqui junto com você, não faz o menor sentido, a gente vai colocar a mão na massa, a gente vai trabalhar na prática de forma conjunta, pra que você consiga ver tudo isso funcionando.

**[04:44]** Mas, novamente galera, não interessa se você tá fazendo curso online, curso ao vivo, o papo, não interessa, documentação sempre vai ser mais do que encorajado você ler. Recomendo muito, pra que você consiga entender como que você consegue trabalhar, legal? Então esse é o site do GRPC, e esse aqui é o site do Protocol Buffers, em conjunto você tem o resultado que a gente precisa pra trabalhar com GRPC, beleza? Então tá aqui, passado pra vocês, no nosso próximo vídeo a gente vai começar a colocar a mão na massa e entender como nós trabalharemos aí com GRPC, beleza? Um grande abraço e vamos nessa!

---

← [REST vs gRPC](../m05-grpc/f316-m05-a06-rest-vs-grpc.md) · [Instalando compilador e plugins](../m05-grpc/f316-m05-a08-instalando-compilador-e-plugins.md) →
