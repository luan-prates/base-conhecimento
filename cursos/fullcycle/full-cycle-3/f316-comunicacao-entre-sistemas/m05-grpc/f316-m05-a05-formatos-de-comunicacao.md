---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Comunicação entre sistemas"
modulo: "gRPC"
aula: 5
titulo: "Formatos de comunicação"
duracao: "06:16"
status: transcrita
conteudo_id: 9935
video_id: "3e8f9331-c3de-4654-9d7f-7038486cdb37"
temas: []
---

# Formatos de comunicação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Comunicação entre sistemas](../f316-comunicacao-entre-sistemas.md) › [gRPC](f316-m05-grpc.md)

← [gRPC HTTP2 e Protocol Buffers](../m05-grpc/f316-m05-a04-grpc-http2-e-protocol-buffers.md) · [REST vs gRPC](../m05-grpc/f316-m05-a06-rest-vs-grpc.md) →

## Transcrição

**[00:00]** Bom pessoal, agora que você teve uma ideia base quando a gente está falando sobre gRPC, protocol buffers e HTTP2, o que a gente tem aqui são formas de comunicação que você, pelo fato de trabalhar com HTTP2, você tem condição de fazer quando você está trabalhando com gRPC. Legal? Então, a primeira forma de comunicação é chamada de unaria ou unary, o que isso significa? Significa o seguinte, você vai ter um client, você vai ter um server e você vai fazer uma requisição para esse server e você vai receber uma response. Nossa Wesley, parece que descobriram o fogo com isso, mas sim, é um tipo de comunicação inclusive que a gente está bem acostumado a trabalhar.

**[00:55]** Então, toda vez que você ver o nome unary ali, você vai ver unary, você vai ver que você tem esse tipo de comunicação, legal? Uma outra forma de comunicação que você vai perceber que nós temos utilizando gRPC é chamada de server streaming, API server streaming, o que isso significa? Significa o seguinte, você vai fazer uma chamada de API utilizando gRPC, lembrando sempre pessoal, API é um nome muito genérico, normalmente quando a gente fala em API a gente lembra de endpoint REST, mas não tem nada a ver, dentro da sua própria aplicação, a assinatura das suas interfaces, os seus métodos, são todas as APIs internas que você utiliza.

**[01:40]** API significa Application Program Interface, então qualquer interface de comunicação entre os seus sistemas, tanto dentro quanto fora do sistema, é uma API, legal? E nesse caso a gente trabalha com server streaming, o que isso significa? Significa que você pode ter, por exemplo, um client, você vai ter um server, e agora a coisa muda, porque o seu client vai mandar uma request, legal? Aí o que vai acontecer? Você recebe uma response aqui pra gente, mas olha só que interessante, quando você recebe uma response, você pode receber várias responses aqui, isso aí galera, nos ajuda muito, o porquê que esse tipo de response, trabalhar com server streaming nos ajuda muito.

**[02:30]** Vamos imaginar que você manda uma solicitação pra um servidor, e esse servidor tem que fazer uma pancada de cálculo, e você quer a resposta o quão mais rápido possível, então ao invés de você mandar a request, ele fazer um processamento, e demorar pra caramba pra responder, pra mandar toda a informação de uma vez pra você, o que ele pode fazer? Ele pode receber sua request, e processando essas informações, conforme ele vai processando, ele já vai enviando pra você, conforme você vai recebendo, você já vai processando essa informação do seu lado, então o processo fica muito mais rápido, não fica algo totalmente serial, porque você já consegue, processar as informações do lado do client, antes mesmo do server terminar de processar e enviar todas as informações de uma vez pra você, o processo já dá pra você perceber que vai ser muito, mas muito mais rápido, legal?

**[03:32]** Agora a gente também tem o oposto, que é chamado de client streaming, o que o client streaming faz? Ele faz o oposto, imagina que você tem o seu client, imagina que por exemplo, você tem que processar um arquivo com um milhão de linhas, e ao invés de você fazer a leitura completa desse arquivo, ou por exemplo, alocar tudo na memória da sua máquina, pra mandar essas informações tudo pro server, o que você pode ir fazendo? Cada ponto que você vai lendo, você já vai mandando a informação pro servidor, aí o servidor já vai processando essa informação, e aí quando o servidor terminar de receber tudo, e processar tudo, ele manda uma única resposta pro client com o resultado, legal?

**[04:22]** Então você consegue esses tipos de atalhos por conta disso, e lembrando galera, isso aqui que a gente tá falando, só é possível por conta do HTTP2, que permite você ter uma conexão persistente entre cliente e servidor, legal? E agora nós temos, pra fechar isso aqui com a cereja no topo do bolo, que é chamado de bidirectional streaming, o que isso significa? Significa que tanto o client quanto o server, eles vão mandando dados continuamente, então o meu client vai mandando informações, e conforme o meu server vai recebendo, ele também vai mandando essas informações.

**[05:12]** Então o client, ele vai recebendo e vai mandando a informação, o server já vai processando, conforme ele for processando, ele já vai retornando um streaming também, um stream de dados pro client já ir recebendo e processando também daquele lado. Então você consegue ter recursos absurdamente fantásticos quando você tá trabalhando com esse tipo de resultado. Galera, eu não sei se você percebeu, mas você consegue entender que aqui a gente tá num outro patamar, por exemplo de uma chamada REST, que a gente manda um envio de uma informação e recebe um outro dado? Eu não sei se você conseguiu sentir o nível de poder que a gente tem nas nossas mãos com esses tipos de comunicação, quando você tá trabalhando com GRPC, beleza?

**[06:04]** No próximo vídeo, eu quero fazer um comparativo sobre REST versus GRPC, pra você entender vantagens e desvantagens de coisas desse tipo, legal? Então vamos nessa!

---

← [gRPC HTTP2 e Protocol Buffers](../m05-grpc/f316-m05-a04-grpc-http2-e-protocol-buffers.md) · [REST vs gRPC](../m05-grpc/f316-m05-a06-rest-vs-grpc.md) →
