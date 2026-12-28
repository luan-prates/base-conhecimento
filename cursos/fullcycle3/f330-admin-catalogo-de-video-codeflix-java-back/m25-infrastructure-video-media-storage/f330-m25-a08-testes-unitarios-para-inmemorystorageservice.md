---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure video media storage"
aula: 8
titulo: "Testes unitários para inmemorystorageservice"
duracao: "11:58"
status: transcrita
conteudo_id: 10002
video_id: "72d03ff9-ee82-4de4-ba67-fac377244a2b"
temas: []
---

# Testes unitários para inmemorystorageservice

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure video media storage](f330-m25-infrastructure-video-media-storage.md)

← [Configurando beans do storageservice](../m25-infrastructure-video-media-storage/f330-m25-a07-configurando-beans-do-storageservice.md) · [Testes unitários para gcstorageservice](../m25-infrastructure-video-media-storage/f330-m25-a09-testes-unitarios-para-gcstorageservice.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai começar os testes do Storage Service e vamos começar testando o In-Memory Storage Service. Então, bora lá. Eu já entrei aqui na nossa classe, eu vou usar o comandinho do IntelliJ para criar uma test class. Eu vou dar ok e ele vai ter criado lá embaixo pra gente no services.local. Esse cara, ele vai ser um teste unitário mesmo. Então, a gente não vai colocar nenhuma annotation pra rodar com o Spring. O que a gente vai fazer aqui então? Vamos declarar o In-Memory Storage Service, dar o nome de target aqui pra ele e já vamos gerar aqui uma nova instância pra gente utilizar nos nossos testes. Beleza, vamos lá. Public void setup, que é aquele métodozinho que vai rodar depois de cada teste e aí que é basicamente .target.reset. Vamos resetar os valores de um teste para o outro. Public void, agora sim vamos começar com os nossos testes. Então, given valid resource when calls store should start test. Legal, vamos lá. Given final var expected resource igual a fixture.videos.resource

**[01:53]** e vamos passar aqui um vídeo mídia de vídeo mesmo. Então, esse é o resource que será criado e final var expected name igual a, vamos gerar um id útil, randômico mesmo. Beleza, então, when target.store expected name expected resource, then a gente vai basicamente, vamos fazer o target.storage.get expected name e aí assertions.assert equals expected resource é a mesma coisa do que está armazenado lá dentro do nosso target. Legal, esse é o teste número um, teste número dois. Então, given valid resource when calls get should retrieve it. Então, a gente vai fazer agora o processo inverso, a gente vai armazenar antes no nosso store, passando o name, passando o resource. Beleza, aí a gente vai passar agora o get, passando o name, final var actual resource e a gente vai chamar o get direto

**[03:34]** porque ele retorna um óptimo. A gente vai chamar o get direto porque a gente sabe que ele existe aqui e a gente vai verificar que o resource é igual a esse cara. Given invalid resource when calls should return should be empty. Então, aqui basicamente a gente não vai setar nada, aqui também não vamos fazer o .get, a gente vai dar um assert true actual resource .isempty e esse cara pode ir pra vala, a gente não precisa dele. Legal, então vamos para o próximo. Deixa eu copiar isso aqui de cima que ele vai nos ajudar. Given invalid prefix when calls list should retrieve all. Beleza, então aqui a gente vai trabalhar com prefixos agora. Então vamos fazer o seguinte, não vamos declarar dessa forma, a gente vai declarar dessa outra forma aqui, list.off. E aí vamos usar aqui vídeo, underline, mas aí de útil. Vamos colocar 3 assim e vamos colocar um chamado image. Legal. .put a gente

**[05:17]** vai precisar colocar todos eles, como o resource não é importante pra gente neste cenário, a gente vai simplesmente fazer o seguinte, expected names .forEach e a gente vai incluir aqui. Beleza, pra cada um daqueles nomes a gente está incluindo aqui, aí a gente vai chamar o método list passando o prefix vídeo, vai retornar os resources e a gente espera que os resources sejam basicamente os 3 primeiros itens e não com este aqui. Então vamos fazer o seguinte, só pra gente ter um cara mais assertivo, name um, ou na verdade vamos fazer assim, vamos fazer esses 3 dessa forma e aí a gente vai list.off. Vamos gerar um novo cara, que é newArrayList, recebendo expected names e a gente adiciona aqui nele, finalVar

**[07:06]** all.addImageUnderline mais id úteis.paraTodosEstesElementos, a gente vai persistir, vamos garantir aqui que ele deve ter 5 elementos aqui no size, daí a gente vai chamar o list, expected names é isso aqui e é isso, beleza, ou seja, fizemos a lista final que a gente espera que retorne, geramos uma nova lista com todos os elementos, então a partir da lista final e mais 2 que é com o prefixo image, pra cada um deles a gente incluiu um cara no storage e verificamos que no storage tem 5, depois a gente chamou o list pro prefixo de vídeo e a gente verificou que só retornou esses caras aqui, simples assim. E por último temos o deleteAll, então vamos aproveitar esse cara aqui, givenValidNamesWhenCallsDeleteShouldDeleteAll.

**[08:23]** Então vamos fazer dessa mesma forma aqui, vamos persistir todos esses caras, tem 5 e a gente vai passar somente estes aqui para deleção e a gente vai garantir que depois restou apenas 2 e restou apenas, vamos fazer o seguinte, vamos criar uma nova lista, ou melhor, vamos inverter essa lista aqui, vamos criar esse cara aqui, vídeos, vai criar a partir de vídeos e a gente vai passar vídeos para serem deletados, depois a gente vai receber image, image e aí aqui a gente não vai usar mais nada, a gente vai usar mais o add, a gente vai usar o addAll, perfeito, e é com base nesses caras aqui que a gente vai esperar que tenha lá no banco de dados.

**[09:36]** .getStorage.values, eu preciso coletar os nomes deles, .values.string, na verdade eu não preciso dos nomes não, eu preciso do keyset, é isso. E aí pode ser aqui, só que ele é um set, perfeito, vamos rolar todos os testes aqui então, só para recapitular esse cara aqui, a gente gerou os vídeos, a gente gerou expected image aqui, geramos uma lista final com todos os dois, para cada um dessa lista final a gente adicionou um recurso, garantiu que tem cinco, mandou fazer o deleteAll, passar no id dos vídeos, e aí verificamos que sobrou apenas dois e sobrou os images.

**[10:39]** Eu mudei esse cara aqui, actual, ah tá, beleza, ele é a comparação aqui de nomes que não está válida, a gente já aprendeu a fazer a comparação aqui de nomes. Contains all actual resources, show de bola, esse cara aqui a gente pode usar aqui também, actual keys, final var, e aí actual resources aqui para nós, show de bola, vamos rodar todos os testes de novo da classe.

**[11:40]** E excelente, todos os testes passaram, então já cobrimos de teste aqui a nossa classezinha de InMemory e a próxima será a GCS. É isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Configurando beans do storageservice](../m25-infrastructure-video-media-storage/f330-m25-a07-configurando-beans-do-storageservice.md) · [Testes unitários para gcstorageservice](../m25-infrastructure-video-media-storage/f330-m25-a09-testes-unitarios-para-gcstorageservice.md) →
