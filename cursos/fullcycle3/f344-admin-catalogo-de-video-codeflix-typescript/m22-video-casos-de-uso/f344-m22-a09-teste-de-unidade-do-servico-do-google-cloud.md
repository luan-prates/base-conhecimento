---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Video - Casos de Uso"
aula: 9
titulo: "Teste de unidade do serviço do Google Cloud Storage"
duracao: "12:21"
status: transcrita
conteudo_id: 12148
video_id: "6a52781a-fdd7-4de0-a23b-00736cbe2606"
temas: []
---

# Teste de unidade do serviço do Google Cloud Storage

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Video - Casos de Uso](f344-m22-video-casos-de-uso.md)

← [Criando serviço para administrar upload no Google Cloud Storage](../m22-video-casos-de-uso/f344-m22-a08-criando-servico-para-administrar-upload-no-google.md) · [Teste de integração do serviço do Google Cloud Storage](../m22-video-casos-de-uso/f344-m22-a10-teste-de-integracao-do-servico-do-google-cloud.md) →

## Transcrição

**[00:00]** Salve-dez, beleza? Continuando a nossa saga, aqui é o nosso CodeFreak, nosso admin do catálogo. Agora, vamos trabalhar com os testes ali no nosso serviço, que vai fazer os uploads e capturar os objetos lá do Google Cloud. Nós já poderíamos fazer um teste integrado para ver se está tudo ok, mas nós temos comportamentos ali, até mesmo... para poder brincar com a instância daquele Storage SDK, que seria interessante fazer um teste de unidade antes, para poder garantir esses comportamentos primordiais. Eu já venho falando isso aqui muito no curso, que, às vezes, a gente negligencia os testes unitários, a unidade, mas eles são muito importantes. Então, a gente, nessa aula, vai fazer um teste junto.

**[00:46]** Eu quero fazer o teste de unidade junto aqui, porque tem várias ciladinhas que podem acontecer. Vamos colocar aqui um google-cloud.storage.spec.ts. Então, nós já sabemos muito bem definir testes, então, vamos mais rapidamente aqui. Então, eu vou criar aqui o unit-testes. E, a cada teste, eu posso criar a instância do google-cloud.storage, o nosso. Então, eu posso colocar a tipagem. Deixa eu colocar a variável minúscula aqui, senão vai dar zeca na hora de tipar. Então, eu importei ela ali. Beleza. Então, no before-each, eu vou criar a instância do Google Cloud Storage, e nós vamos acabar fazendo primeiro a criação do storage-sdk, que vai ser a instância, essa instânciazinha aqui.

**[02:02]** Então, eu vou fazer um new nela. Nós conseguimos passar também o arquivo, aquele arquivo JSON, mas nós vamos passar a variável de ambiente. Então, aqui eu vou passar um objeto com credentials, e aqui eu passo o config.google-credentials. Vamos criar aqui um primeiro teste. Vamos colocar assim, só para ele ir executando, aqui a gente vê o resultado disso. E aí, com o testwatch, vamos ver o que aconteceu. Então, eu consegui fazer a criação dessa instância.

**[02:53]** Então, eu vou criar aqui o meu Google Cloud Storage, e eu vou colocar aqui o meu Google Cloud Storage. Então, eu vou colocar aqui o meu Google Cloud Storage, então, eu vou criar aqui o meu Google Cloud Storage, passando o sdk e passando o bucket name. Então, bucket name é igual ao bucket name. Então, aqui, passei também. Show de bola. Então, lembrando, isso aqui é um teste de unidade, ele tem que ser rápido, não vou fazer o upload. Vamos, pelo menos, criar o cenário que a gente quer testar aqui, se eu quero armazenar o arquivo. Eu quero fazer um store, em que eu vou passar as informações, os dados, eu gero o debuffer, a gente aprendeu a gerar um dos dados aqui do buffer, é só fazer um from passando qualquer coisa que eu quiser.

**[03:52]** Vou colocar aqui, por exemplo, o data. O id seria onde seria armazenado, vamos colocar um location barra 1.txt, e o mtype vai ser, nesse caso aqui, um textplain. Isso aqui seria o nosso teste de integração, mas eu quero só fazer a simulação disso, para ver se tudo está ok. Então, no final das contas, vamos ver aqui o que vai rolar com isso. Cara, ele vai demorar um pouquinho, justamente porque ele fez a conexão com o Google Cloud. Vamos ver se ele conseguiu fazer o armazenamento, a gente atualiza aqui o bucket.

**[04:38]** Aqui é o location, 1.txt, eu posso fazer o download do arquivo, acho que aqui eu não consigo acessar, ele colocou editar metadados, olha lá, o textplain. Então, deu certo. O nosso teste não é esse aqui, exatamente o que eu quero fazer. Eu quero evitar que ele faça esse store. No final das contas, o que vai fazer, que vai jogar o arquivo para lá, vai ser esse save aqui. Então, eu vou fazer o seguinte, eu vou criar um save mock, que vai ser um digest.fn, com uma implementação que não vai ter nada.

**[05:27]** A mock implementation, então, a gente vai chamar uma função que vai acabar não resultando em nada. Aí, eu vou criar a implementação do meu mock, do file desse carinha aqui, que aí, quando eu tiver um objeto, eu vou ter um objeto em que vai ter um save, que é igual ao meu save mock. Então, eu consigo ver as chamadas de todo mundo aqui. Aí, eu preciso fazer um outro mock aqui no bucket, porque quando eu fizer o bucket file, ele tem que retornar a instância do meu mock. Então, eu vou fazer assim, aqui nesse storage.sdk, que é essa instância, eu vou ter que armazená-la, na verdade, em uma variável storage.sdk, vai ser igual ao meu sdk.

**[06:37]** Eu posso usar o just.spy.on passando a instância, e aí, eu vou ter um método bucket, a gente está pegando aqui a instância do sdk e estou fazendo o mock aqui no bucket. Então, eu vou ter uma nova implementação, eu não quero só fazer o spy.on, eu quero sobrescrever. Então, eu vou ter aqui uma função que vai acabar retornando um novo objeto em que eu tenho um file que é o meu file mock. Instância do meu file. Aí, ele vai encher a passinha por conta do tipo, vou colocar um sn ali, porque não vai ser do mesmo tipo. Beleza. Agora, eu tenho que tirar esse const daqui, porque eu tenho que usar a variável com lat, a variável global aqui no nosso scope.

**[07:28]** Vamos salvar aqui para ele tirar esse errinho. Beleza. Então, olha só, a gente mockou o save, o file e o bucket. Então, quando acessa aqui o bucket, ele devolve o bucket lá que vai ter o file, e dentro do file vai ter o save, a gente mockou tudo. Porque aí, agora, que fica interessante, porque ele não vai fazer o upload, eu posso ver se o meu storage.bucket é chamado, ele precisa ser chamado toHaveCalledWith, posso usar esse cara aqui. Ele tem que ter sido chamado com o bucket que está ali na nossa variável.

**[08:18]** O file mock precisa ter sido chamado, a função aqui do file, porque ele é uma função aqui. Precisa ser chamado com o location 1.txt, que é o ID que é passado para ele, e expect saveMock precisa ser chamado aqui com o buffer. Tem um segundo parâmetro que são os metadados. Vamos ver se deu certo. Olha só, aqui também está ok. Até para mostrar que a gente não está fazendo o upload, vamos excluir esse arquivo aqui, acho que exclui, né?

**[09:07]** Como que eu excluo o arquivo? Está aí uma boa pergunta aqui. Acho que deve ter uma opção de excluir ali pela interface. Então, vamos salvar aqui novamente. Aqui tem um botãozinho de atualizar sem atualizar a página inteira. Até atualizar o refresh mesmo, não tem nada ali. Então, isso aqui, de fato, é um teste de unidade e a gente até já viu aqui que o config Google Credentials está vindo sem nenhum probleminha, porque o jsonParse que está sendo feito lá no config aqui, se ele não identificasse um json válido, iria acontecer um erro, porque ele estoura um erro.

**[09:54]** Então, eu posso fazer aqui a implementação, deixa eu até pegar a do get, a gente já entendeu como funciona, já tem ela aqui também. Vou fazer no get ali, então, eu vou fazer o mock do getMetadata, que é esse cara aqui que eu vou chamar. Vou acabar fazendo o mock do download. Então, quando eu chamar essa função aqui, ela vai acabar devolvendo, eu vou trabalhar com a promessa, eu uso um promise resolve, ele retorna um array com essas duas informações aqui. A gente nem vai acabar utilizando. O download retorna um array com a primeira posição, que é o buffer.

**[10:43]** Então, eu faço um mock do file contendo o getMetadata e o download, que a gente obtém aqui esse file, vai ter esses dois mocks ali agora. E tem o bucket que nós temos que mockar, como a gente fez aqui em cima. Então, agora, quando eu fizer um getLocation aqui, ele vai ter que ter chamado o bucket com o bucket, aí o fileMock tem que ter sido chamado com o caminho aqui, que a gente quer capturar, foi passado como parâmetro, aí eu quero ver se o getMetadata foi chamado, e aqui tem o name que a gente não está precisando, acho que agora deu certo. Então, pronto.

**[11:29]** Esse comportamento aqui, olha só, deu várias linhas. Esse teste de unidade, ele executa rápido, e a gente já valida aqui vários comportamentos. Claro que no início eu fiz só uma chamadinha lá para o Google Cloud para poder garantir que está ok, mas esse teste de unidade aqui já garante que a gente não quebrou o comportamento muito mais rápido do que o teste de integração. O teste de integração dá mais tesão de ver o arquivo lá, mas aqui a gente já fez esses vários mocks aí, garantindo que os parâmetros estão indo para o lugar correto, que tudo está sendo capturado, que as promessas estão sendo chamadas, tudo bonitinho. E a gente viu também aqui o retorno, o resultado, que é o objeto capturado lá, com o DERA e com o MIMETYPE.

**[12:15]** Show de bola, pessoal. Então, na próxima aula vamos fazer o teste de integração. É isso aí e até a próxima.

---

← [Criando serviço para administrar upload no Google Cloud Storage](../m22-video-casos-de-uso/f344-m22-a08-criando-servico-para-administrar-upload-no-google.md) · [Teste de integração do serviço do Google Cloud Storage](../m22-video-casos-de-uso/f344-m22-a10-teste-de-integracao-do-servico-do-google-cloud.md) →
