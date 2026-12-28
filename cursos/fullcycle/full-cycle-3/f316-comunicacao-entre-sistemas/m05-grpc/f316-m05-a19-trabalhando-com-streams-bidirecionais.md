---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Comunicação entre sistemas"
modulo: "gRPC"
aula: 19
titulo: "Trabalhando com streams bidirecionais"
duracao: "07:45"
status: transcrita
conteudo_id: 9953
video_id: "ce43d9a9-d5c8-4955-93a4-0ad9fb90b30d"
temas: []
---

# Trabalhando com streams bidirecionais

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Comunicação entre sistemas](../f316-comunicacao-entre-sistemas.md) › [gRPC](f316-m05-grpc.md)

← [Trabalhando com stream](../m05-grpc/f316-m05-a18-trabalhando-com-stream.md) · [Código-fonte](../m06-service-discovery-e-consul/f316-m06-a01-codigo-fonte.md) →

## Transcrição

**[00:00]** Bom, pessoal, no nosso vídeo anterior a gente fez a implementação de tudo aqui utilizando simplesmente essa ferramenta, esse recurso de stream, que é algo fantástico quando a gente tem no gRPC. Agora o que eu vou fazer? Nós vamos dar um passo a mais e vamos fazer o seguinte, lembra que eu falei para você que a gente tem aquela opção de trabalhar de forma bidirecional? Eu vou mandando os dados e esse cara vai retornando o resultado? A gente vai nessa pegada? Então a gente vai fazer isso, que é um stream bidirecional. Como que eu vou fazer isso? Eu vou fazer exatamente como a gente fez no Create Category Stream, mas eu vou fazer isso de forma bidirecional.

**[00:48]** Então olha só, eu vou colocar RPC, Create Category Stream bidirectional e aqui, olha só que interessante, ele vai mandar um stream de categoria request e vai retornar um stream de categoria, agora não é de list, é de categoria normal, porque ele manda um, recebe um, entendeu o que a gente está fazendo? Então conforme ele vai mandando, o outro lado vai recebendo e vai retornando, essa pegada. Agora a gente tem os dois lados se falando aqui agora. Vamos fazer? Vamos! Então vamos lá, rodar o nosso Proto de novo, a gente tem que olhar que nós vamos ter agora uma outra interface, vamos procurar aqui, Server Interface, olha só, Create Stream bidirectional, escrevi errado, galera eu vou arrumar isso aqui e vou gerar de novo o Proto.

**[01:52]** Stream bidirectional, beleza, vamos lá, bidirectional, onde ele recebe aqui o stream, legal? Então beleza galera, olha só o que a gente vai fazer agora, a pegada vai ser um pouquinho diferente, mas nada tão complexo com o que a gente acabou de fazer, vai ser o seguinte, eu vou criar uma função aqui, que vai ser um método, CdeCategory, CategoryService, que vai ter o CreateCategoryStreamBidirecional, que vai receber um stream, que vai ser um pb.CategoryServiceBidirectionalServer, esse cara aqui, bidirectionalServer, e um erro no final.

**[03:00]** Legal? Tamo junto! Agora, olha só que interessante, a gente vai mandando os dados e vai recebendo a informação em seguida. Então o que eu vou fazer? Aqui do lado do servidor eu vou criar um for já de cara, e esse for, o que ele vai fazer? Nós vamos pegar uma categoria e a gente vai receber esse dado, a gente vai ver se esse dado chega no final, porque daí ele sai, lembra que a gente fez? Então se chegar até o final, a gente retorna já de cara, se tiver algum erro, ele retorna o erro também. Agora que aconteceu isso, eu vou ter que criar a minha categoria. Então vamos lá, criei a minha categoria, se tiver erro, retorna o erro aqui pra gente também.

**[03:52]** Legal? Feito isso, o que eu tenho que fazer agora? Eu tenho que mandar o dado de resposta, porque eu estou recebendo a chamada, agora eu vou retornar. Então eu estou recebendo o dado via stream e estou retornando o dado via stream também. Então percebe, aqui tem o stream receiver e agora a gente vai ter o stream sender, que vai ser esse cara aqui, erro igual a stream.send e agora eu vou pegar a minha categoria e vou preencher aqui. Vamos lá, vamos preencher essa categoria, id, categoria result, name, description e está feito.

**[04:37]** Se tiver algum erro aqui, eu retorno o erro, beleza? Então se você perceber, aqui eu vou recebendo várias categorias, vou criando. Quando terminar, eu mando o resultado tudo de uma vez, legal? Agora, aqui é diferente, eu vou recebendo a categoria e conforme eu vou recebendo, eu já vou enviando o resultado, percebe a diferença? Então você está me enviando um monte de categoria, eu já estou processando e estou te enviando o resultado das categorias que eu já vou criando. Galera, vocês conseguem sentir o poder que uma parada dessa tem? A pessoa vai mandando os dados e eu já vou processando tudo isso de forma bidirecional para a gente.

**[05:26]** É muito louco o poder que os RPC tem em relação a qualquer outra tecnologia que hoje em dia tem que ficar fazendo diversas requests, a gente já tem um canal aberto aqui, legal? Vamos ver essa parada funcionando? Vamos! Então eu vou dar um go run, rodando a aplicação, vou no nosso querido Evans e vamos rodar. Agora eu vou colocar o seguinte, call createCategoryStreamBidirecional, vou dar um enter, então ele vai pedir o nome, presta atenção, na minha categoria, cat1b, cat1. Olha só, presta atenção o que vai acontecer, quando eu der um enter, o servidor vai receber o stream de dados e já vai retornar o resultado, e o canal de comunicação está aberto.

**[06:25]** Então olha só, já recebi o resultado aqui, percebe? Agora é que ele só não indentou certo, agora eu vou colocar assim, cat2b, cat2. Olha só, vou dar um enter e já recebi o resultado. Você consegue perceber, cat3b, cat3, o que vai acontecer? Eu dou um enter e já recebo o resultado. Quando eu finalizar, vou dar um ctrl d aqui, ele vai cair aqui nessa condição e vai sair. Então vou dar um enter, enter não, ctrl d, saiu e acabou, galera! Você consegue entender o nível de facilidade que a gente tem, o nível de performance que a gente consegue atingir, somente de trabalhar com streams bidirecionais?

**[07:24]** Então o GRPC, ele consegue trazer essas opções para você aí. Beleza? Bom galera, era isso aí que eu queria falar sobre esse momento aqui, em relação do lado do servidor. A gente está usando o Evans como client. Mas, obviamente, a gente tem o lado do client também. Então vamos lá galera, um grande abraço e é isso aí!

---

← [Trabalhando com stream](../m05-grpc/f316-m05-a18-trabalhando-com-stream.md) · [Código-fonte](../m06-service-discovery-e-consul/f316-m06-a01-codigo-fonte.md) →
