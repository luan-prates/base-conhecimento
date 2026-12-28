---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Comunicação entre sistemas"
modulo: "gRPC"
aula: 11
titulo: "Fazendo geração de código com protoc"
duracao: "04:02"
status: transcrita
conteudo_id: 9941
video_id: "f1572983-8de3-4bab-84b4-777cc4f378e0"
temas: []
---

# Fazendo geração de código com protoc

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Comunicação entre sistemas](../f316-comunicacao-entre-sistemas.md) › [gRPC](f316-m05-grpc.md)

← [Criando nosso protofile](../m05-grpc/f316-m05-a10-criando-nosso-protofile.md) · [Implementando CreateCategory](../m05-grpc/f316-m05-a12-implementando-createcategory.md) →

## Transcrição

**[00:00]** Bom pessoal, agora que nós já temos o início do nosso categorio, o request, o response, o nosso service, o que eu vou fazer agora aqui pra mim? Eu vou fazer o seguinte, eu vou chegar aqui e eu vou rodar um comando, Qual que é esse comando? Vai ser o seguinte, proto se, opa, proto se, é, menos, menos, espera um pouquinho, aqui, proto se, menos, menos, go out, igual a ponto, tá? O ponto é o contexto onde ele vai gravar, onde ele vai gerar o arquivo, legal? Isso aqui galera, é a chamada do nosso plugin pro arquivo go, que ele vai gerar a entidade nossa, basicamente, os arquivos dessas nossas mensagens aqui do protocol buffer. Esse menos menos go traço gRPC out, ele vai gerar o arquivo e as interfaces nossas, para a gente conseguir falar com esse cara utilizando o gRPC, são dois arquivos que ele gera. E aqui a gente vai passar o caminho do nosso arquivo proto, que nesse nosso caso aqui é course, category.proto, vou dar um enter e prontinho. Se você for olhar agora aqui, dentro de internal, ele criou uma pastinha chamada pb. Deixa eu dar um go

**[01:43]** mod tide aqui pra ele, pra ele baixar os pacotes, e agora se eu for aqui na minha pasta pb, você vai ver que eu tenho dois arquivos, o course, category gRPC pb e o course, category pb.go. Se eu for aqui no pb, você vai ver aqui, que eu tenho, basicamente, os dados da minha categoria. Então, se você olhar, eu tenho get id, get name, get description, eu tenho a minha request, e eu tenho aqui, se você for olhar, eu vou ter a minha response. Todo esse arquivo gerado aqui pra ele, é tudo muito louco galera, esse arquivo você não pode editar. E do outro lado, você vai ver que a gente tem esse do gRPC. O do gRPC, você vai perceber que nós temos uma interface, e essa interface aqui, o que ela vai nos mostrar? É como que você vai criar essa nossa categoria. Olha só que interessante.

**[02:50]** Create category, e vai retornar a nossa response. É muito comum você ver a interface, a interface é essa aqui, a interface do client, aqui pra gente, quando você vai fazer alguma chamada, pra você conseguir trabalhar, e você tem a chamada da interface do server, que tem que ter, pelo menos, esse método aqui. A gente já vai falar sobre isso, tá? Mas o importante aqui, é você entender que nós temos esse tipo de arquivo aqui, legal? Esse é pra falar com gRPC, e esse, opa, e o outro, é pra falar com o nosso querido protocol buffers, legal? No nosso próximo vídeo, o que que a gente vai fazer? Nós vamos criar um service, utilizando o nosso cara aí, o nosso arquivo, essas especificações que foram geradas automaticamente pra gente. E daí, depois disso, nós vamos criar um servidor gRPC, e vamos acessar, fazer as chamadas nesse nosso servidor.

**[04:01]** Então, vamos nessa!

---

← [Criando nosso protofile](../m05-grpc/f316-m05-a10-criando-nosso-protofile.md) · [Implementando CreateCategory](../m05-grpc/f316-m05-a12-implementando-createcategory.md) →
