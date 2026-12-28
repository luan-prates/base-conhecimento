---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Comunicação entre sistemas"
modulo: "gRPC"
aula: 10
titulo: "Criando nosso protofile"
duracao: "07:03"
status: transcrita
conteudo_id: 9940
video_id: "a37dd492-015b-4c7e-8332-7c58f420d99d"
temas: []
---

# Criando nosso protofile

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Comunicação entre sistemas](../f316-comunicacao-entre-sistemas.md) › [gRPC](f316-m05-grpc.md)

← [Fazendo setup do projeto](../m05-grpc/f316-m05-a09-fazendo-setup-do-projeto.md) · [Fazendo geração de código com protoc](../m05-grpc/f316-m05-a11-fazendo-geracao-de-codigo-com-protoc.md) →

## Transcrição

**[00:00]** Bom pessoal, agora vamos então trabalhar aí com essa definição do Protofile. Para facilitar nossa vida, eu vou criar uma pasta aqui fora mesmo, não no interno, chamada de Proto. O que essa pasta vai ter? Eu vou criar um arquivo aqui pra gente, que eu vou chamar ele de courseCategory.proto. O nome é indiferente aqui pra gente, tá? O importante nesse momento é você conseguir escrever seu Protofile. Uma dica, tá? Você que está utilizando o VSCode, vai aqui nas Extensions, digita aqui, Proto Call Buffers.

**[00:51]** E aqui ele vai ter diversos plugins, deixa eu ver qual que eu tenho aqui. Eu acho que é Protofile, deixa eu ver. Ele tem o ProtoLink, deixa eu ver qual que eu instalei galera. Eu instalei esse aqui, VSCode ProtoTree. É esse cara aqui que eu estou utilizando. Funciona bem, de boas, tem outros plugins que você pode testar também depois. Legal? Então, a primeira coisa que você precisa fazer é ter aqui, syntax igual a ProtoTree, ponto e vírgula. Legal? Normalmente tudo que você fizer aqui vai ter ponto e vírgula e as aspas sempre duplas. Agora, o que acontece galera?

**[01:38]** Quando nós vamos rodar esse cara, eu vou pedir pra na hora da geração, a gente escolher o nome do nosso package. Lembra, todo o nosso arquivo Go tem um package aqui em cima, então eu vou escolher o nome de um package. É muito comum, por convenção, você escolher esse nome, pb. Por que pb, Proto Call Buffers? Basicamente isso. Legal? Porém, isso aqui vai definir o nome do nosso pacote, mas eu tenho que dizer aonde esse pacote vai ser instalado, baseado na linguagem de programação que você está utilizando. Então no caso aqui do Go, eu vou colocar assim, Option, Go Package, e eu vou chamar assim, internal barra pb.

**[02:30]** Por que eu vou colocar internal? Pra ele vai criar uma pasta pb aqui dentro da nossa pasta internal aqui pra gente. Legal? Com isso aqui, estou setado pra eu conseguir agora iniciar o meu processo aqui com o Proto Call Buffers. Legal? Então a primeira coisa que eu vou começar a fazer aqui pra gente é o nosso mundo das nossas categorias. Então vamos lá. Como é que funciona a parte de categoria? Eu tenho uma message, que vai ser Category, e essa minha categoria, ela vai ter uma string, que vai ser um id, que é igual a 1, uma string que vai ter um name, que é igual a 2, e uma string que tem uma description, que é igual a 3.

**[03:16]** Legal? Lembrando, pessoal, que esse 1, 2 e 3 é somente a ordem conforme você vai colocando. Nada além disso aqui pra você. Fora isso, toda vez que você for receber um resultado de uma categoria, você pode retornar diversas categorias. Eu vou dar um exemplo assim. Eu posso colocar assim, Message, Category, Response. Imagina que eu vou fazer uma chamada e vou receber um resultado. Essa minha Response, por exemplo, é do tipo Category, que tem a minha variável chamada Category aqui pra mim.

**[04:03]** Tranquilo, galera? Isso aqui é muito importante pra gente conseguir trabalhar. Agora, olha só que interessante, pessoal. Uma vez que eu tenho isso aqui, eu posso querer fazer algumas coisas. Eu posso imaginar o seguinte, eu quero criar um serviço aqui pra mim, e esse meu serviço vai ser um serviço de categoria pra eu trabalhar aqui com o nosso querido RPC. Então, eu vou fazer o seguinte, eu vou criar aqui Service, e eu vou chamar esse cara de Category, Service, e aqui eu vou fazer a minha definição. Como que vai ser a minha definição?

**[04:48]** Eu vou precisar fazer uma requisição, ou seja, uma Request, pra eu receber uma Response em relação à minha categoria. Como que é a minha Request, no final das contas, quando eu for criar uma categoria? Eu posso fazer o seguinte, eu posso chegar aqui e fazer assim, Message, Category, vou fazer assim, Create Category, Request, e aqui eu vou ter o que? O Name e a Description. Por que eu estou dizendo isso? Porque a minha categoria retorna o ID, então eu não quero o ID.

**[05:34]** Na minha Request, eu não passo o ID porque eu não sei o ID ainda, e a minha Response eu vou receber a minha categoria inteira, incluindo o meu ID. Então isso aqui que é importante você entender. Eu tenho a minha categoria, eu tenho a Request pra eu criar uma, e eu tenho a minha Response que retorna uma categoria pra mim. Como que eu posso fazer agora aqui? Eu vou simplesmente fazer o seguinte, eu vou criar um serviço chamado RPC, Create Category, onde ele vai enviar uma categoria Request e vai retornar uma categoria Response aqui pra gente. E depois, no final, normalmente o que você vai ver que a gente faz, coloca, abre e fecha chaves aqui.

**[06:25]** Legal? Então, com isso aqui, a gente já consegue fazer muita coisa. Olha só que legal, galera, a gente já consegue fazer bastante coisa aqui com essa nossa categoria Request e categoria Response. No nosso próximo vídeo, o que a gente vai fazer? A gente vai fazer a geração dos nossos dois arquivos, para que nós possamos trabalhar com o gRPC, tendo esse serviço aqui que nós vamos ter que criar. Beleza? É isso aí, galera, um grande abraço e até o nosso próximo vídeo.

---

← [Fazendo setup do projeto](../m05-grpc/f316-m05-a09-fazendo-setup-do-projeto.md) · [Fazendo geração de código com protoc](../m05-grpc/f316-m05-a11-fazendo-geracao-de-codigo-com-protoc.md) →
