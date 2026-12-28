---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Domain Events"
aula: 4
titulo: "Disparando eventos do agregado de vídeo"
duracao: "15:59"
status: transcrita
conteudo_id: 11977
video_id: "a7e4a801-3403-42c3-9f30-0e2b622646ea"
temas: []
---

# Disparando eventos do agregado de vídeo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Domain Events](f344-m20-domain-events.md)

← [Disparando domain events](../m20-domain-events/f344-m20-a03-disparando-domain-events.md) · [Formas diferentes de disparar os eventos de domínio](../m20-domain-events/f344-m20-a05-formas-diferentes-de-disparar-os-eventos-de.md) →

## Transcrição

**[00:00]** Salve, nerds. Beleza? Continuamos a acessar aqui o nosso Codeflex, o nosso domínio do catálogo. Agora, vamos pegar esse conhecimento novo que nós adquirimos de Domain Events e utilizá-lo ali no vídeo. E a gente vai utilizar para os uploads ali do trailer e do vídeo, fazendo com que aquele método que a gente chamou lá na criação e também quando a gente faz o replace do trailer e do vídeo para poder ver se a gente marca o established como true, agora nós podemos trabalhar com eventos deixando a nossa implementação mais limpa. Então, bora aqui para o nosso agregado de vídeo. Vamos criar primeiro um evento para quando um vídeo for criado, eu gero um novo evento para a gente poder ter uma outra variedade.

**[00:48]** Eu posso criar aqui dentro do Domain, um Domain Events. Aí, a gente pode colocar todos os eventos dentro dessa pasta. Aí, a gente vai criar sempre dessa forma. Isso é um meio que um padrão de todo mundo que trabalha com DDD. Eu coloco alguma coisa created, sempre no passado. A gente sempre fala do evento como algo que ocorreu. Então, vídeo created, alguma coisa criada no passado. Vídeo created, alguma coisa que aconteceu, feita. Eu estou colocando .event ali para poder ficar fácil de a gente pesquisar. Eu vou pegar o que eu já tenho aqui, para até ficar mais fácil, porque é muita coisa para poder digitar, mas o Domain Event de criação vai ser basicamente pegar as informações, eu quero pegar todas as informações da criação do vídeo e jogar no meu evento.

**[01:48]** Você não precisa, necessariamente, jogar todas as informações no evento, somente as informações que são necessárias. Isso você vai modificando ao longo do tempo. Por isso que você pode colocar o evento de forma versionada, porque isso vai te ajudar a controlar... Quem está lendo vai ver ali, espera aí, essa versão que eu não leio, etc., conseguir rastrear bugs, aquela coisa que a gente estava falando, de a gente saber ao longo do tempo das mudanças. É como se eu tivesse uma API. Eu tenho uma nova versão da API, eu tenho que saber lidar com ela. Eu não sei lidar com ela, eu tenho que usar a versão antiga. E, às vezes, na hora que eu estou lidando com essas versões, dependendo de como eu estou trabalhando, se eu estiver com fila para poder processar esses eventos, eu posso estar processando a versão 1, 2 e 3, estão presentes ali na minha fila, e isso acontece.

**[02:47]** E aí você vai ter o handler ali, dependendo da versão, ele vai saber lidar com o evento de uma forma diferenciada. Então, para o construtor, que agora tem muita coisa, ele vai ter uma propriedade. Aí eu tenho lá o ID do agregado, que é obrigatório, a versão do evento, o OCU, onde eu coloquei aqui em cima. E aí eles podem até ser read-only. Acho que ele não vai chear ali. Estou colocando aqui de forma separada. Se for separação, inclusive, eu posso colocar assim. E aí tem todas as informações aqui. No caso dos objetos de valores, a gente coloca o objeto de valor na íntegra.

**[03:35]** Mas, no caso dos objetos de valores do pilô, a gente não tem garantia que eles vão estar presentes. Então, aqui, na verdade, vai ser banner, que eu tenho que importar. Thumbnail. ThumbnailRef. Trailer. E vídeo mídia. Pronto. Deixa eu ver se eu tenho que tirar alguma coisa daqui. Provavelmente, aqui em cima ainda está. Então, vamos pegar...

**[04:25]** esses carinhas aqui, jogando para cá, porque aí é só tirar o read-only daqui. Aí tem essas duas agora que não são mais utilizadas. A gente economiza duas linhas, apesar de ter acrescentado mais. Então, é posicionar as informações. Então, os objetos de valores vão na íntegra como eles estão. Você passa... No caso dos... relacionamentos, que são a coleção, eu prefiro trabalhar com a coleção, porque eu prefiro trabalhar com a coleção. Então, eu vou colocar aqui, os relacionamentos, que são a coleção, eu prefiro trabalhar com eles como um array, porque depois, se a gente precisar... serializar e deserializar, isso pode acontecer, às vezes, de jogar esse evento por uma fila, fica mais fácil trabalhando com o array ali.

**[05:15]** Mas também ele já está dentro do agregado, já está tudo bonitinho, validado. Então, a gente não vai precisar de se preocupar com duplicações e coisas do tipo. Então, aqui, na hora que a gente vai fazer a nossa criação, depois que eu criei, a gente vai fazer um apply event, new video created, e aí a gente vai passar todas aquelas informações. A ideia é passar tudo. Vamos ver se o Copilot me ajuda aqui. Ele passou tudo. Deixa eu ver se está tudo correto. Ele passou todas as informações bonitinhas, e aqui tem que ser o value somente, para a gente poder ter a coleção dos relacionamentos, created yet, tudo ok.

**[06:07]** Então, o nosso agregado agora tem de aumentar, justamente por conta dessa aplicação. Lembrando que a aplicação só vai fazer o disparo local. Eu consigo enxergar isso num outro método. Vamos criar agora o evento, que vai rastrear quando eu tiver um novo audiovisual feito o payload dele. Então, vamos criar aqui video audio media replaced, que a gente tem as operações. É bom, ela está ótimamente ligada com o nome do verbo ali, que a gente está utilizando.

**[06:55]** Então, eu tenho o export do video audio media replaced, que implementa o IDomain event. A gente vai ter aqui o aggregate ID, que é o video ID, o ocurrent on e o event fashion. Agora, eu tenho o meu construtor. Eu passo aqui, eu passo... É, eu vou colocar...

**[07:43]** Acho que colocando aqui em cima vai ficar melhor. Eu preciso da mídia que eu fiz o replaced. Aí, esse evento pode servir tanto para o trailer quanto para o video media. Então, eu vou importar o trailer aqui também. E eu quero saber... Seria interessante, apesar de a gente ter essa classe aqui, qual seria o media type, só para a gente poder controlar aqui o literal de trailer ou video. Vai ficar fácil de fazer a verificação. Então, não tem essa obrigação de você só colocar os campos do agregado.

**[08:30]** Você pode colocar alguma lógica aqui, algum campo a mais, que vai fazer sentido. Então, aqui no construtor, a gente vai acabar recebendo... É bom colocar, apesar de ter três propriedades, para não ter três propriedades no construtor, type, audio, video, media, replaced, props. Aí, eu tenho o aggregate ID, o media e o media type. Então... Aqui vai ser props.aggregateID.

**[09:17]** Aí, vamos colocar as outras propriedades. Pronto, está aqui o nosso evento. Agora, esse evento vai ser disparado... ...quando a gente fizer o replace aqui dos dois. Então, apply event new video, audio, media, replaced. Então, aqui eu vou passar o video ID, o type e o media. Então, aqui eu vou passar o video ID, o trailer, o novo trailer, e o type é trailer. E, no caso do replace do vídeo, eu passo...

**[10:07]** Aqui, vídeo, e aqui, vídeo também. E aí, o que vai ser o ganho em relação ao mark as published? Que, para esse agregado, estaria ótimo, mas a gente está vendo aqui um conceito que vai acabar mais te ajudando em agregados mais complexos, que você vai repetindo métodos através das operações para poder processar, desencadear outras coisas, e vai perdendo o controle disso. Então, agora, a gente não vai precisar mais desse cara aqui. A gente não vai precisar mais desse cara aqui. Ele vai ficar dessa forma aqui, como uma regra, mas que ela vai ser disparada através dos eventos.

**[10:54]** Então, vamos fazer aqui o seguinte. A gente vai chegar no construtor. Eu vou fazer um register handler. Eu quero pegar o vídeo createdEvent.name. Eu vou ligar ele com o método, que vai ser um onVideoCreated.bindThis, que vai ser o método que a gente vai criar ali abaixo. Porque, quando eu estou criando o vídeo, pode ser que eu já tenha os uploads. Pode ser? Então, também, eu vou ter que verificar que se o published pode ser mudado para true. Aí, eu vou repetir a linha de novo.

**[11:45]** Agora, pegando o evento do replaced, então, audioMediaReplaced.name. Aí, eu posso colocar aqui um on audioVideoMediaReplaced. Pronto. Então, a gente registra isso aqui no construtor. Agora, vamos descer. Vamos colocar isso aqui para o finalzinho. Depois do validate ou antes do validate? Acho que vou colocar antes do validate. Então, eu tenho o onVideoCreated. Fica fácil, porque a gente sabe que ele recebe um vídeoCreatedEvent.

**[12:38]** Apesar que o nosso método aqui do private, então, agora, ele vai ser passado lá para baixo. Para a gente poder manter aquela regra lá do Uncle Bob, que a gente vai usar esse método. Aqui, quando a gente tem o isPublished igual a true, eu vou retornar, não preciso fazer nada. Mas, caso contrário, a gente vai tentar marcar o published como true e ele vai fazer essa verificação. Agora, a gente faz um onAudioVideoMediaReplaced, a gente recebe o evento. A mesma história, é o mesmo código.

**[13:24]** Eu não preciso de nenhum dado do evento. Acho que se eu colocar onDiscord aqui, ele ainda vai chear por causa do slint. Então, a gente ignora essa linha. Ignora essa linha também, porque a gente não está precisando de nada do evento. Como eu falei, a gente poderia deixar da forma que está, mas eu estou fazendo aqui para poder mostrar o poder disso. Porque agora, os nossos métodos ficam livres. Eles só disparam o evento e deixam para quem estiver interessado processar o que quiser. Olha que legal. Inclusive, a gente até pode colocar aqui tryMarkAsPublished, porque a gente não vai marcar diretamente como publicado, a gente vai tentar marcar.

**[14:27]** O método tem que ficar bem claro o que ele vai fazer. Beleza. Show de bola, pessoal. Olha que legal isso. Então, por isso que a gente tem que criar o de criação, porque o de criação também pode ser que a gente tenha os uploads tudo bonitinho aqui. Apesar que usando o construtor, pode vir lá do banco de dados, já com o expunded. Então, acaba que toda vez que a gente criar... Apesar que quando a gente estiver criando vindo do banco de dados, nós não vamos usar aqui o create. Somente os métodos, somente as operações que lançam os eventos aqui. Nesse caso, está lançando localmente, mas ainda ele vai ser lançado para o restante da aplicação poder executar alguma coisa quando o evento acontecer, mas executando somente o construtor, o evento não é executado.

**[15:28]** Então, acaba que esse método aqui não seria executado quando vem lá do banco de dados. A gente tem que tomar esses cuidados para não ter esses efeitos colaterais, o efeito em cascata, que a gente, às vezes, pode perder o controle. Então, no construtor, a gente não deve forçar o lançamento de nada, somente operações de negócio que disparam os nossos eventos. Show de bola. Na próxima aula, a gente vai terminar os testes aqui do Tester Builder e do agregado que a gente fecha todo esse cerco aí. Então, é isso aí e até a próxima.

---

← [Disparando domain events](../m20-domain-events/f344-m20-a03-disparando-domain-events.md) · [Formas diferentes de disparar os eventos de domínio](../m20-domain-events/f344-m20-a05-formas-diferentes-de-disparar-os-eventos-de.md) →
