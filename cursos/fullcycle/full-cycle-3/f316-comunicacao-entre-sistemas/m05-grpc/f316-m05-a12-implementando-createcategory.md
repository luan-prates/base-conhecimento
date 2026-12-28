---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Comunicação entre sistemas"
modulo: "gRPC"
aula: 12
titulo: "Implementando CreateCategory"
duracao: "07:21"
status: transcrita
conteudo_id: 9942
video_id: "ea5bd16b-8982-4537-b2c9-85800d461d7c"
temas: []
---

# Implementando CreateCategory

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Comunicação entre sistemas](../f316-comunicacao-entre-sistemas.md) › [gRPC](f316-m05-grpc.md)

← [Fazendo geração de código com protoc](../m05-grpc/f316-m05-a11-fazendo-geracao-de-codigo-com-protoc.md) · [Criando servidor gRPC](../m05-grpc/f316-m05-a13-criando-servidor-grpc.md) →

## Transcrição

**[00:00]** Bom pessoal, no nosso vídeo anterior a gente fez a geração desses nossos arquivos e agora o que eu vou fazer? Dentro dessa nossa pasta interna eu vou criar uma pasta chamada services, e aqui dentro de services eu vou criar um arquivo chamado category.go. Aqui dentro eu vou criar o package services e agora olha só o que eu vou fazer. Eu vou criar um type aqui chamado category services que vai ser uma struct aqui pra gente, aqui pra nós. O que que acontece aqui pessoal? Pra você dizer que você está criando esse serviço, obrigatoriamente você vai ter que importar um cara chamado pb, que é o protocol buffers do nosso pacote, unimplemented category services server, que é esse cara aqui, vamos olhar aqui, unimplemented category services server.

**[01:03]** Por que? Porque esse arquivo ele ajuda a fazer, ele gera compatibilidade com outras versões e também ele possibilita que você consiga adicionar outros métodos depois, mesmo se você quiser fazer outras chamadas. Então basicamente eu vou colocar aqui pb.unimplemented method category services server, e você vai perceber aqui que ele já importou aqui pra mim. Outra coisa que eu vou precisar aqui é o meu category db, que vai ser database.category, que eu quero acessar a categoria. Category db é database.category, por que que ele não está chamando?

**[01:50]** Porque ele é engraçadinho aqui pra gente, beleza. Agora sim, o que que eu vou fazer também? Eu vou criar um método de criação, desse nosso cara, vou passar o meu db aqui como parâmetro, e maravilha! Agora com isso pessoal, eu preciso criar a minha categoria. Como que eu vou criar? Eu preciso ter um método, com uma assinatura exata, pra eu implementar a minha interface. Como que é essa assinatura exata? Eu vou receber como entrada um create category request, e vou retornar um category response com um erro. Se eu for olhar aqui, eu tenho o contexto, request, response e o erro.

**[02:41]** Então é basicamente essa interface que eu preciso implementar. Ele inclusive traz aqui, category request, category response. Então se eu chegar aqui, copiar esse cara, botar ele aqui e mudar pra ser category service, você vai ver agora, que eu tenho que colocar o pb aqui na frente, e o pb aqui na frente, você vai ver agora que eu tenho esse nosso método, não está implementado, a gente está retornando esse response new, e a gente está retornando o nosso erro aqui como não implementado.

**[03:27]** O que eu vou fazer agora é a gente fazer essa nossa implementação. Se você perceber, aqui no meu contexto, que ele recebe, ele precisa ter aqui a nossa variável pra gente colocar. Eu vou colocar essa variável como in, aqui pra gente, o nosso contexto ctx. Então agora eu estou com o meu método bonitão. Esse in é a nossa input, a nossa request que a gente está recebendo, e o contexto ctx, caso você queira trabalhar com contexto, você pode pegar dados de headers e coisas desse tipo. Agora, o que eu vou fazer? Eu vou criar aqui um category error 2.sc.categorydb.create, e agora eu vou colocar in.name, in.description.

**[04:22]** E com isso agora, esse in vem do nosso request. E agora eu vou verificar se tem erro, se não tiver erro, beleza, acabei de criar. Agora o que eu preciso? Eu preciso retornar a minha category nesse formato dessa minha response. Então eu vou fazer o seguinte, category response, dois pontos igual, apb category response, onde eu vou ter agora o id, eu vou ter o name, e eu vou ter o meu description aqui pra mim. Legal? E agora eu tenho que retornar o meu category response e o meu erro. O meu erro, se não deu nenhum erro, é um branco, concorda? Então eu vou fazer o seguinte agora, eu vou dar um return, category response, e o new aqui pra mim.

**[05:16]** Deixa eu só ver o que que ele tá bravo aqui comigo, anão, field, deixa eu só ver o que que ele tá bravão aqui, category response, é ponto categoria, id, name, description. Galera isso aqui tá certo, hein? Por que que ele tá muito bravo? Ah, é porque o meu category response, não é categoria response, o response ele tem uma categoria. Então o meu response ele tem, aqui tem que ser uma categoria, vamos lá, o Visual Studio Code tá bravo aqui, cara, vamos lá, isso aqui é uma categoria, e aqui eu vou retornar uma categoria response, então vamos lá, vou chamar esse aqui de pb.categoryresponse, que vai receber a nossa categoria response aqui com o erro.

**[06:30]** Legal? Com isso aqui, galera, a gente tá feliz e contente, tá? Lembrando que a minha response, tá, só pra você saber, eu não obrigatoriamente precisaria retornar uma categoria response, eu poderia retornar categoria direto aqui também, tá? Não estaria errado, e aqui também não tá errado, depende muito de como você quer trabalhar. Legal? Então tá aqui, ó, fizemos a implementação desse serviço, então com esse serviço aqui, registrado pra gente, esse nosso category server, o que que vai acontecer? Eu sou capaz de criar um servidor de RPC. No próximo vídeo nós vamos fazer a criação desse servidor, vamos botar isso aí tudo pra rodar, e depois a gente vai sair implementando outros métodos, beleza?

**[07:19]** Um grande abraço e até o nosso próximo vídeo.

---

← [Fazendo geração de código com protoc](../m05-grpc/f316-m05-a11-fazendo-geracao-de-codigo-com-protoc.md) · [Criando servidor gRPC](../m05-grpc/f316-m05-a13-criando-servidor-grpc.md) →
