---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "API de video"
aula: 5
titulo: "Implementando o endpoint de criação de draft de video"
duracao: "06:59"
status: transcrita
conteudo_id: 10247
video_id: "1f90ea80-ae8c-4f61-9017-906f9c73cde3"
temas: []
---

# Implementando o endpoint de criação de draft de video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [API de video](f330-m29-api-de-video.md)

← [Testes integrados do endpoint de criação de draft de video](../m29-api-de-video/f330-m29-a04-testes-integrados-do-endpoint-de-criacao-de-draft.md) · [Testes integrados do endpoint de get de video por id](../m29-api-de-video/f330-m29-a06-testes-integrados-do-endpoint-de-get-de-video-por.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e na aula de hoje a gente vai começar a implementação do nosso método de create partial que a gente fez o TDD na última aula. Então bora lá, vamos começar criando esse modelzinho aqui, ele vai ficar aqui dentro da infrastructure, search main, cadê, video models, a gente vai colocar aqui, então shift insert, alt insert, alt insert, javaclass, create video request, beleza, deixa eu colapsar pra gente focar no centro da tela aqui, ele na verdade é um record class, então vamos começar aqui, JSON property, title, string title, vamos duplicar essa linha por algumas vezes e aí vamos alterar, então description, duration, que é um double duration, year underline launched, e ele é um integer, caso envie algum valor nulo, senão ele vai dar um no pointer, a gente vai ver como primitivo, opened, boolean, opened, published, boolean,

**[01:54]** published, rating, string rating, cast underline members, aqui não tem esse underline não, aqui é junto, então published, cast underline members, ele é um set de string e ele é um camel case, deixa eu selecionar isso aqui, duplicar esse de baixo, melhor, cast member, categories, passar pra cá, e genres, passar pra cá, show de bola, já temos a nossa model de entrada, vamos agora lá na nossa video API, pra gente incluir aqui na video API o método, então a gente vai basicamente precisar disso aqui, vamos copiar isso aqui tudo e a gente muda aqui embaixo, então ele é o create partial, ao invés disso aqui tudo, remove isso aqui tudo, a gente até pode colocar na mesma linha, e remove isso aqui também, então, request body, pra fazer o bind do que tá vindo, para o create video request, e aqui as respostas, são as mesmas, create a new video without medias, e a diferença, como a gente vai diferenciar os dois, se os dois são barra vídeos e post, um post pra

**[03:39]** barra vídeos, a diferença é aqui, o consume, desse de cima, é multi-parte form data, então quando vier com o header, content type, multi-parte form data, ele vai cair aqui em cima, quando vier com o header, multi-parte, multi-parte não né, application, json value, ele vai cair aqui embaixo, e aí os dois produzem um json, não tem problema. Beleza, aqui ó, vamos já import class, né, pra parar de quebrar, agora a gente vai abrir aqui o controller, video controller, e vamos incluir o novo método, com a ajuda da IDE, que é, alt enter, implement methods, create partial, beleza, final aqui, padrão, e agora a gente vai fazer aqui o nosso códigozinho, que é muito parecido inclusive com o que tá aqui, então vamos copiar esse cara aqui, vamos colocar aqui, a diferença é que agora a gente vai pegar daqui esses caras né, então, ponto title, ponto description, launched ad, opa esse é o launched ad, payload ponto duration, deixa eu copiar agora aqui sim, opa peraí, eu pulei algum, title description year launched, deixa eu ver, title description launch year duration, tá certo, launch year duration, agora, aqui em cima tá assim também,

**[05:30]** é isso aí, opened, published, rating, categories, genres, cast members, e o resto não tem. Esse constructor ainda não existe, né, esse factory method, então vamos criar um, vamos criar um só pra facilitar pros consumidores, e aqui dentro a gente esconde esse montante de nulo aqui que vai ser passado, beleza, vai passar pro comando, vai criar, vai devolver o output, e é isso. Bom, vamos voltar lá pro nosso teste, vamos executar o nosso create partial, esperando que tudo passe, perfeito, o teste passou com sucesso, create partial é isso, bastante simples, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes integrados do endpoint de criação de draft de video](../m29-api-de-video/f330-m29-a04-testes-integrados-do-endpoint-de-criacao-de-draft.md) · [Testes integrados do endpoint de get de video por id](../m29-api-de-video/f330-m29-a06-testes-integrados-do-endpoint-de-get-de-video-por.md) →
