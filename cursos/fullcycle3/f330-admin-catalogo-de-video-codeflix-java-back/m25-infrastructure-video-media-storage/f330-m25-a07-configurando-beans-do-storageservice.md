---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure video media storage"
aula: 7
titulo: "Configurando beans do storageservice"
duracao: "05:31"
status: transcrita
conteudo_id: 10001
video_id: "c58f97c6-8c6f-443e-b3b1-2fbf33b9952e"
temas: []
---

# Configurando beans do storageservice

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure video media storage](f330-m25-infrastructure-video-media-storage.md)

← [Refatorando a classe de resource](../m25-infrastructure-video-media-storage/f330-m25-a06-refatorando-a-classe-de-resource.md) · [Testes unitários para inmemorystorageservice](../m25-infrastructure-video-media-storage/f330-m25-a08-testes-unitarios-para-inmemorystorageservice.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai configurar os bins do nosso querido Storage Service que a gente andou criando na aula anterior e o qual nas próximas aulas a gente vai fazer os testes. Então, bora lá. Se a gente voltar lá do nosso infrastructure.source.main.java.video.services.incl.local a gente não colocou em nenhum deles o arroba component. A gente não colocou nada disso. Então, o que a gente vai fazer? Nesse gcStorageService e no inMemoryStorageService a gente não vai colocar arroba component neles. A gente vai fazer uma configuração declarativa dos bins através de uma nova classe de configuração que a gente vai criar agora chamada StorageConfig.

**[01:01]** Como essa classe refere-se a parte de storage dentro da aplicação e não a parte de conexão com o storage externo do Google, por isso que ela tem uma classe nova à parte e específica para ela. Beleza, então arroba configuration para dizer para o Spring que essa é uma classe de configuração, que ele precisa fazer a inspeção desses bins e aí a gente vai declarar então, começar declarando a primeira versão do StorageService que é a versão do próprio Google, gcStorageService e aí vamos retornar um new gcStorageService.

**[01:47]** Esse cara tem dois parâmetros, que é o parâmetro do bucket e o parâmetro do storage. Então, a gente vai precisar injetar aqui o nosso GoogleStorageProperties e vamos precisar também injetar o finalStorage do Google. A gente vai passar props.getBucket e storage. Esse cara, para ele ser um bin do Spring, a gente precisa anotar ele com o arroba bin e a gente precisa anotar ele com o arroba profile também, porque eu quero que esse cara só suba em development e em production.

**[02:37]** Tirando esses profiles aqui, ele não vai subir. Então, como por exemplo para test, para test, ele não vai subir. Para test, quem que vai subir então? Vamos criar a segunda declaração de StorageService, que é o gcStorageService, que retorna new gcStorageService e esse cara também é um bin, só que esse cara, ele vai ter uma anotation chamada condition on missing bin, ou seja, se o Spring, na hora de subir todo o seu contexto, identificar que nenhum bin do tipo StorageService foi criado, ele vai usar esse cara para criar o bin, porque tem essa anotação, dado que nenhum bin foi criado, então cria a partir dessa minha declaração daqui.

**[03:35]** Perfeito? E aí a gente pode até deixar aqui, name StorageService mesmo e o nome entre os dois a ser compartilhado. Normalmente o Spring pega o nome do bin a partir do nome do método, mas não tem como a gente colocar o mesmo nome de método aqui para os dois caras. O Java não deixa... Opa, ele deixou, mas acho que ele só não passou o computador ainda, porque não pode. Beleza, vamos fazer um teste aqui então? Vamos tentar subir nossa aplicação aqui como Profile de Development, é o Profile padrão, eu vou pôr o Breakpoint aqui, vou pôr o Breakpoint aqui, e eu vou mostrar para vocês a diferença de subir para Development e depois subir rodando um teste. Então o Development vai cair no Breakpoint aqui do g6-storage, passou aqui, beleza, vai instanciar, olha lá, caiu no Breakpoint do g6-storage, vou dar F9 aqui, ele não vai cair aqui embaixo, então já estartou, beleza. Agora se a gente for rodar algum teste aqui, por exemplo, um teste integrado, eu vou fazer um teste do Default Video Gateway Test, que roda com o arroba integration test, ele vai cair aqui embaixo e não mais aqui em cima, porque o Profile é test integration, ou só teste, aí tá vendo, caiu lá embaixo, e aí não vai cair mais lá em cima, e é assim que a gente consegue fazer

**[05:18]** configurações de BIM de uma maneira bem eficiente. Legal? Bom, é isso, espero que vocês tenham gostado, e deixo vocês na próxima aula.

---

← [Refatorando a classe de resource](../m25-infrastructure-video-media-storage/f330-m25-a06-refatorando-a-classe-de-resource.md) · [Testes unitários para inmemorystorageservice](../m25-infrastructure-video-media-storage/f330-m25-a08-testes-unitarios-para-inmemorystorageservice.md) →
