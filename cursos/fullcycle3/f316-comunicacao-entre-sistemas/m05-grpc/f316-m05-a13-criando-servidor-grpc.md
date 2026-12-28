---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Comunicação entre sistemas"
modulo: "gRPC"
aula: 13
titulo: "Criando servidor gRPC"
duracao: "05:13"
status: transcrita
conteudo_id: 9943
video_id: "6a852806-87b8-42f1-8d2c-03bc8e789257"
temas: []
---

# Criando servidor gRPC

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Comunicação entre sistemas](../f316-comunicacao-entre-sistemas.md) › [gRPC](f316-m05-grpc.md)

← [Implementando CreateCategory](../m05-grpc/f316-m05-a12-implementando-createcategory.md) · [Interagindo com evans](../m05-grpc/f316-m05-a14-interagindo-com-evans.md) →

## Transcrição

**[00:00]** Bom pessoal, agora que nós conseguimos fazer essa façanha de implementar esse nosso método, a gente vai criar o nosso servidor gRPC, legal? Como que nós vamos criar o nosso servidor gRPC? Eu vou criar aqui a nossa pastinha cmd, vou criar aqui uma outra pasta chamada gRPC server, e aqui eu vou criar o meu arquivo main.go. No meu arquivo main.go, eu vou criar a minha função main, que é a minha função de entry point, a minha função principal, quando eu acesso aqui a minha aplicação. E agora, o que eu vou fazer? Eu vou, primeira coisa, abrir a conexão com o banco de dados.

**[00:46]** Então eu vou colocar db error sql.open, vou colocar que eu vou trabalhar com o SQLite Tree aqui para mim. Se tiver algum erro, ele vai dar um panic aqui para a gente, e depois eu vou dar um defer close. Agora, o que eu vou fazer? Eu vou criar o meu category db, dois pontos igual a database.newcategory. Estou com o meu banco de dados? Estou. O que eu preciso? o meu category service, dois pontos igual a services.newcategory, recebendo o meu category db aqui, e o meu category db aqui.

**[01:38]** Agora que a gente recebeu esse nosso amigo, nós temos o servidor, o serviço criado aqui para a gente. Concorda comigo? O meu serviço aqui criadão. Tendo o meu serviço, agora eu vou fazer o que? Eu vou criar o meu grpc server, e olha só como é complexo, grpc server, dois pontos igual a grpc.newserver. Prontinho pessoal, criei o meu grpc server. Agora o que eu preciso fazer? Eu preciso registrar esse nosso serviço no nosso servidor grpc server. Como que eu faço isso?

**[02:24]** Aqui ele já criou essa possibilidade para mim, ele tem um register, está vendo? Esse register aqui resolve o nosso problema, ou seja, implementação zero do nosso lado. Aqui eu vou dar um pb.register, onde eu vou passar o meu grpc server e o meu serviço. Ou seja, agora eu estou atachando o meu serviço com o meu servidor grpc. Agora que eu faço isso, eu preciso abrir uma conexão tcp para que eu consiga falar com o grpc, ou seja, eu tenho que abrir uma porta tcp. Como que eu faço isso com o Go?

**[03:11]** É bem simples, a gente vai colocar um listener e um error, e eu vou falar net.listen tcp e a porta padrão do grpc é a 50.0.51. Somente dessa forma, a gente já está com essa porta aberta. Agora o que vai acontecer? Se eu não conseguir abrir, eu vou dar um panic e simplesmente eu vou inicializar o meu servidor grpc. Eu vou inicializar de uma forma que caso ele não consiga inicializar, ele já retorna um erro para a gente. Então eu vou colocar assim, if error, dois pontos igual a grpc server.server, se ele tiver erro, for diferente de NULL, ele vai dar um panic aqui, legal?

**[04:00]** E agora nós já temos o nosso servidor grpc implementado. Pessoal, fala a verdade, isso aqui é a nossa implementação. Uma outra coisa que eu quero fazer aqui pessoal, somente para a gente conseguir interagir, nós vamos utilizar um client grpc chamado Evans, e para que ele funcione a gente precisa utilizar Reflection, Reflection é quando ele consegue ler e processar sua própria informação. Então, para isso, o que eu vou fazer, eu vou colocar assim, reflection.register grpc server, lembrando que ele está importando tudo isso aqui para a gente, Reflection com grpc.

**[04:57]** Você já vai entender o porquê que esse cara vai nos ajudar, legal? Pessoal, criamos o nosso server grpc, nosso próximo passo vai ser fazer o que? Vai ser interagir com esse servidor. Então vamos lá.

---

← [Implementando CreateCategory](../m05-grpc/f316-m05-a12-implementando-createcategory.md) · [Interagindo com evans](../m05-grpc/f316-m05-a14-interagindo-com-evans.md) →
