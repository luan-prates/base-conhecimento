---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Comunicação entre sistemas"
modulo: "gRPC"
aula: 6
titulo: "REST vs gRPC"
duracao: "04:58"
status: transcrita
conteudo_id: 9936
video_id: "919a36df-e8f1-47d3-a9f2-5232e2f91554"
temas: []
---

# REST vs gRPC

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Comunicação entre sistemas](../f316-comunicacao-entre-sistemas.md) › [gRPC](f316-m05-grpc.md)

← [Formatos de comunicação](../m05-grpc/f316-m05-a05-formatos-de-comunicacao.md) · [gRPC vs Protocol Buffers](../m05-grpc/f316-m05-a07-grpc-vs-protocol-buffers.md) →

## Transcrição

**[00:00]** Bom pessoal, agora que a gente entendeu de forma geral o formato de comunicação quando a gente está trabalhando com GRPC, você vai ver agora que nós temos um comparativo bem simples em relação a REST. Então vamos lá, quando a gente está falando de REST, a gente está falando de texto, a gente está falando de um JSON que a gente vai enviar, que eles normalmente eles trafegam. Você vai perceber que ele é unidirecional, então você tem que mandar uma REQUEST para receber uma RESPONSE. Ele tem uma alta latência, por quê? Porque ele vai mandar o REQUEST, aí o server vai ter que processar totalmente essa REQUEST, para daí conseguir mandar uma RESPONSE. Então você não consegue ter atalhos para fazer multiprocessamento. Outra coisa, você não tem um contrato necessariamente específico quando você trabalha com REST. Obviamente existem maneiras, existem documentações que você acaba criando para que você consiga evitar, mas é muito comum, por exemplo, alguém mandar um número no formato de string. Quebra ali o outro cara que vai ler essa informação. Então normalmente o REST a gente tem um escopo muito mais aberto, você não tem um contrato muito rígido quando você está trabalhando com REST.

**[01:22]** Outra coisa, você não tem suporte a streaming, ou seja, você manda a informação e recebe do outro lado e fecha a conexão. E também com REST você precisa ter um design pré-definido. E o que isso significa, galera? Você tem os métodos POST, PUT, DELETE, PET, GET, e você tem aquele padrão de URLs que você vai utilizar para trabalhar com REST. Agora, se você pensar dessa forma, no final das contas você tem um CRUD. REST, no final do dia, ele acaba sendo formatos de CRUD, mas eventualmente você pode querer fazer algo que fuja necessariamente de um CRUD.

**[02:10]** Você manda uma informação para ser processada, essa informação pode ter diversos outros dados captados de tudo quanto é lugar, e você não tem que ficar preso necessariamente a esse design. Legal? Normalmente o que você vai fazer? Você vai utilizar bibliotecas de terceiro tanto quanto client, quanto para servidores, para você poder fazer uma conexão, porque você depende de uma implementação para ler o HTTP. Já no caso do protocolo do caso do gRPC, ao invés de texto e JSON, você tem protocolo buffers. Então nesse nosso caso aí pra gente é muito mais rápido, muito menor e etc. Ele é bidirecional e assíncrono. O que isso significa? Que eu consigo mandar as informações, eu consigo ir recebendo as informações e eu consigo ir processando essas informações assincronamente, não sei nem se essa palavra existe, mas que vai fazer com que a gente tem uma velocidade muito maior, não só na transmissão dos dados, mas no processamento das duas pontas. Você tem uma latência muito mais baixa, você tem um contrato pré-definido, ou seja, você vai trabalhar com os protofiles, focado ali no protocolo buffer, onde as duas pontas, tendo o mesmo protofile, o que vai acontecer? Você garante que você tem um contrato definido e você vai evitar problemas quando você trabalha de forma, vamos dizer, schemeless, em relação ao REST. Outra coisa, você tem suporte a streaming, ou seja, a gente consegue fazer essas comunicações, você tem um

**[03:51]** design livre, ou seja, o seu design não é pré-definido, eu posso criar uma função que seja, sei lá, cria um carro no sistema, cadastra uma categoria, mexe no curso e depois responde a posição do cliente, com uma única chamada. No REST, você vai ver que a coisa não funciona muito dessa forma. Outra coisa, a gente trabalha muito com geração de código no gRPC, então você evita muito menos erro e, normalmente, se você consegue trabalhar com bibliotecas nativas, você tem muito menos problema ainda. Você vai ver isso na prática, quando a gente começar a fazer toda essa implementação com o UGOL. Beleza? E o que mais? Bom galera, é isso. Daqui pra frente eu vou dar uma navegada no site do gRPC, aí pra você, e depois, o que nós faremos no final das contas, nós vamos colocar um pouco a mão na massa.

**[04:56]** Então, vamos nessa galera!

---

← [Formatos de comunicação](../m05-grpc/f316-m05-a05-formatos-de-comunicacao.md) · [gRPC vs Protocol Buffers](../m05-grpc/f316-m05-a07-grpc-vs-protocol-buffers.md) →
