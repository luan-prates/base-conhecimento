---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Comunicação entre sistemas"
modulo: "gRPC"
aula: 17
titulo: "Buscando uma categoria"
duracao: "03:24"
status: transcrita
conteudo_id: 9951
video_id: "13aa835f-e8bf-4660-ae98-0b3ecbcb0968"
temas: []
---

# Buscando uma categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Comunicação entre sistemas](../f316-comunicacao-entre-sistemas.md) › [gRPC](f316-m05-grpc.md)

← [Listando categories](../m05-grpc/f316-m05-a16-listando-categories.md) · [Trabalhando com stream](../m05-grpc/f316-m05-a18-trabalhando-com-stream.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora que nós já estamos listando as nossas categorias, o que vamos fazer? Nós vamos querer pegar uma categoria em específico. Como que eu posso fazer isso? Eu posso chegar aqui e criar um GetCategory aqui, então vou colocar RPC, GetCategory, e aqui não é blank, aqui eu quero pegar uma categoria em específico, tá? Como que eu consigo fazer isso? Aqui eu tenho o CategoryRequest, quando eu vou solicitar, mas eu vou criar um outro camarada aqui, tá? Eu vou chamar aqui um MessageCategoryGetRequest, onde eu passo o ID do cara, o nosso ID para pegar a categoria.

**[00:56]** E aí eu vou retornar uma categoria inteira para esse nosso serviço. Feito isso, o que nós vamos fazer? ProtoC, novamente, né, ProtoC, rodei, então se eu for agora aqui no meu arquivo dele, eu tenho que ter mais um item aqui nessa minha interface, que é o GetCategory. Como que eu vou fazer isso agora? Vou chegar lá no meu serviço e vou criar o meu GetCategory. Vamos ver se o meu VS Code ajuda aqui pra gente. Se não ajudar, beleza, vamos ver, eu acho que já ajudou, né?

**[01:42]** Então vamos lá, GetCategory, onde eu tenho o contexto e eu tenho o input, que é o nosso CategoryGetRequest, lembra? Que é esse nosso amigo aqui que tem o ID, legal? Com isso, eu tenho que retornar uma categoria inteira, ou um erro. Então eu vou buscar, e perceba que a minha entrada aqui, de IN, é o ID. E aí ele vai buscar, vai retornar a categoria como Response, e vai trazer aqui no final. Legal? Isso pra gente, pessoal, é muito importante, porque com isso nós já conseguimos ter esse resultado. Vamos ver se isso aqui funciona com o que a gente acabou de fazer.

**[02:29]** Então eu vou dar aqui, vou rodar a minha aplicação, Go Run, vou sair, deixa eu copiar uma categoria qualquer aqui, vou sair, vou entrar de novo, Call, GetCategory, qual que é o ID? Putz, eu não copiei o ID certo, vamos ver se eu consigo voltar aqui e pegar, vou pegar essa aqui mesmo, CTRL-C, CTRL-V, vou dar um Enter, e olha o que ele retornou, retornou a categoria agora aqui pra mim. Isso pra gente, pessoal, é muito, mas muito importante mesmo. No próximo vídeo, nós vamos falar sobre um outro assunto bem importante, ainda tendo a ver com a categoria, que são Streams.

**[03:21]** Então vamos nessa, até o nosso próximo vídeo.

---

← [Listando categories](../m05-grpc/f316-m05-a16-listando-categories.md) · [Trabalhando com stream](../m05-grpc/f316-m05-a18-trabalhando-com-stream.md) →
