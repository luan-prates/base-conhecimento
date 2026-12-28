---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Comunicação entre sistemas"
modulo: "gRPC"
aula: 15
titulo: "Criando categoryList no protofile"
duracao: "02:54"
status: transcrita
conteudo_id: 9945
video_id: "324a337a-b3cc-4c98-8495-21d08989fa7c"
temas: []
---

# Criando categoryList no protofile

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Comunicação entre sistemas](../f316-comunicacao-entre-sistemas.md) › [gRPC](f316-m05-grpc.md)

← [Interagindo com evans](../m05-grpc/f316-m05-a14-interagindo-com-evans.md) · [Listando categories](../m05-grpc/f316-m05-a16-listando-categories.md) →

## Transcrição

**[00:00]** Bom pessoal, no nosso vídeo anterior, a gente já conseguiu fazer a criação da nossa categoria. Vamos voltar aqui para o nosso Protofile, porque agora eu quero criar um outro serviço para a gente. Esse nosso serviço, ele vai nos possibilitar a criar, a pegar várias categorias. Como que eu consigo pegar várias categorias aqui? Basicamente, eu vou ter que enviar nada, ou seja, eu vou enviar nada de informação e vou receber uma lista de categorias. Como que eu tenho uma lista de categorias, galera? Eu vou criar uma mensagem aqui, deixa eu tirar, por enquanto, o Category Response.

**[00:49]** Eu vou criar uma mensagem aqui. Essa nossa mensagem, ela vai ser o quê? Eu vou chamar de Category List, que ela vai ser aqui, Repeated Categories, ou seja, eu vou receber diversas categorias aqui dentro. Então aqui é o tipo categorias, o tipo categoria, que o nome da nossa variável é Categories e ela é Repeated, porque eu posso receber várias aqui para a gente. E agora, o que eu vou fazer? Eu vou criar um serviço aqui para mim chamado de List Categories. Então vamos fazer o seguinte, vou criar aqui, RPC, List Categories, onde eu vou enviar nada e retornar uma lista.

**[01:44]** Porém, se você perceber, ele já xiou, não existe enviar nada. Eu sempre tenho que enviar uma mensagem. Então, o que é muito comum a gente fazer, é criar uma mensagem em branco. Então eu vou criar Message, Blank, Abre e Fecha. E agora eu vou mandar uma mensagem em branco aqui, Blank. E estou feliz e contente aqui com a minha listagem. Então o que eu vou fazer agora? Eu simplesmente vou chegar aqui e vou rodar, vou ter que gerar o meu programa. Então eu vou dar um Proto C, ele vai gerar o nosso arquivo. Então se eu olhar aqui agora, a nossa interface tem que ser diferente, porque ele tem List Categories agora, que recebe Blank e retorna uma Category List.

**[02:41]** E depois, o que nós vamos fazer no final das contas, é implementar esse módulo, implementar isso aí para a gente poder receber esse resultado. Então vamos nessa, meu povo!

---

← [Interagindo com evans](../m05-grpc/f316-m05-a14-interagindo-com-evans.md) · [Listando categories](../m05-grpc/f316-m05-a16-listando-categories.md) →
