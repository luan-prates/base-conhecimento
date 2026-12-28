---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "gRPC"
modulo: "Protocol Buffer"
aula: 1
titulo: "Introdução"
duracao: "04:41"
status: transcrita
conteudo_id: 15697
video_id: "0de474a5-2677-4d83-9cef-ca9e4f50728b"
temas: []
---

# Introdução

[Full Cycle 4.0](../../00-full-cycle-4.md) › [gRPC](../f407-grpc.md) › [Protocol Buffer](f407-m03-protocol-buffer.md)

← [Benchmarking - HTTP 1.1 vs HTTP 2](../m02-introducao/f407-m02-a05-benchmarking-http-1-1-vs-http-2.md) · [Criando o primeiro arquivo .proto](../m03-protocol-buffer/f407-m03-a02-criando-o-primeiro-arquivo-proto.md) →

## Transcrição

**[00:00]** Bom pessoal, a partir de agora nós teremos algumas aulas para nós entendermos mais a fundo como funciona o protocol buffer, que é essencial para nós começarmos a trabalhar com o gRPC. Eu já expliquei para vocês anteriormente que o protocol buffer é o formato de serialização padrão utilizado pelo gRPC. Porém, esses dois projetos, o protocol buffer e o gRPC, eles não estão interligados, porque eles são projetos independentes, uma vez que o protocol buffer, ele pode funcionar em outros cenários, ele é utilizado na verdade em outros cenários, que não seja gRPC, e o gRPC também pode funcionar com outros formatos de serialização, apesar que o protocol buffer é de longe o mais utilizado, e esse formato de serialização, ele funciona para dados chipados e estruturados, Então, se você tem um cenário onde você precisa compartilhar informações, transmitir informações tipadas e estruturadas, ou mesmo persistir, armazenar dados tipados e estruturados, o protocol buffer pode ser uma opção interessante.

**[01:00]** Uma vez que ele é um formato compacto, um formato binário, o parsing vai acontecer de uma forma rápida e bem eficiente. Ele é cross-language, então ele tem compatibilidade com várias linguagens e ele é otimizado para funcionar da forma mais performática em cada uma dessas linguagens. Nós temos aqui também que o protocol buffer fornece uma IDL. Quando nós falamos em RPC, implementações de RPC de uma forma geral, geralmente nós temos uma linguagem de definição de interface ou de definição de serviço, através da qual nós vamos definir quais são os serviços que o nosso server está expondo ou que nós queremos consumir e vamos definir também quais são os formatos dos dados de entrada e saída de cada um desses serviços.

**[01:46]** É preciso que o client saiba muito bem o que o server está expondo e o server também vai dizer quais são os formatos esperados para cada um dos serviços. Portanto, cada linguagem ou cada implementação de RPC geralmente tem uma interface Definition Language e para o gRPC não é diferente. Porém, ele utiliza a IDL, a Interface Definition Language e para o gRPC não é diferente, porém ele utiliza a IDL, a interface Definition Language, que é oferecida pelo próprio Protocol Buffer. Então Protocol Buffer, além de ser um formato de serialização, ele também possui essa IDL que é utilizada pelo gRPC. Nós vamos definir as mensagens e serviços utilizando essa IDL e tudo isso acontece através de arquivos .proto. Então nós teremos esses arquivos em cada um dos projetos em que nós utilizaremos o gRPC independente da linguagem.

**[02:34]** Este arquivo .proto não está relacionado a nenhuma linguagem, então se você está criando o seu server em C Sharp e o seu cliente em Java, por exemplo, você terá ali no seu projeto um arquivo pronto que é exatamente igual em ambos os projetos. Exatamente não, pode ter algumas diferenças que nós veremos mais adiante, porém a definição dos serviços e do tipo de entrada e saída são exatamente os mesmos para que a comunicação aconteça de forma adequada. Mas como isso funciona? Como nós vamos trabalhar com isso na prática? Eu extraí este diagrama da própria documentação do protocol buffer, onde ele mostra qual é o fluxo que nós temos quando nós trabalhamos com o protocol buffer. Primeiro, nós precisamos criar este arquivo .prot, que é o nosso contrato, é a definição do nosso contrato.

**[03:23]** Depois, nós vamos gerar um código fonte utilizando um compilador do protocol buffer. Então, nós temos esse compilador que, de acordo com a linguagem que nós queremos utilizar, com a qual nós queremos trabalhar, nós vamos especificar o parâmetro dessa linguagem. O protocolo, ou o compiler do protocol buffer, vai ler o arquivo .proto e vai gerar um código-fonte naquela linguagem específica. Então, cada projeto em cada linguagem precisa compilar o arquivo .proto para que as classes ou as structs sejam geradas naquela linguagem com a qual nós estamos trabalhando. Logo depois, após nós termos esse código-fonte, nós vamos compilar o código-fonte que foi gerado pelo protocolo ou pelo compilador do protocol buffer.

**[04:09]** E a partir de então, nós estamos aptos a começar a trabalhar de fato, porque nós vamos utilizar as classes que foram geradas pelo compilador para nós serializarmos, para nós compartilharmos e para nós deserializarmos as informações. e para nós deserializarmos as informações. Então, esse aqui é um resumo do que é o protocol buffer, mas é claro que isso vai ficar muito mais tranquilo de nós entendermos, vai ficar muito mais evidente a partir do nosso primeiro exemplo. Nós iremos criar na próxima aula o nosso primeiro arquivo .proto.

---

← [Benchmarking - HTTP 1.1 vs HTTP 2](../m02-introducao/f407-m02-a05-benchmarking-http-1-1-vs-http-2.md) · [Criando o primeiro arquivo .proto](../m03-protocol-buffer/f407-m03-a02-criando-o-primeiro-arquivo-proto.md) →
