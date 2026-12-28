---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 54
titulo: "Implementando o caminho feliz no use case GetVideo"
duracao: "10:44"
status: transcrita
conteudo_id: 10084
video_id: "db013bb7-40d5-419e-92c7-31c450d4f8a2"
temas: []
---

# Implementando o caminho feliz no use case GetVideo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Testando o caminho feliz do GetVideo](../m16-videos-use-cases/f336-m16-a53-testando-o-caminho-feliz-do-getvideo.md) · [Refactoring criando o VideoModelOutput](../m16-videos-use-cases/f336-m16-a55-refactoring-criando-o-videomodeloutput.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo a mais uma aula. E bom, essa aula aqui a gente vai dar para o segmento, então, a gente fez o teste aqui, do GET, o caminho feliz, e agora a gente vai partir para a implementação. Por enquanto, a gente não está conseguindo ainda rodar, porque não está nem rodando, não está nem buildando. Esse aqui é o GET, o nosso GET aqui, né? E vamos lá então, vamos implementar esse cara, né? Bom, a gente, na verdade, a gente não tem nada, né? A gente vai primeiro fazer o nosso output, depois fazer o nosso input, depois fazer a nossa interface, e fazer o nosso use case. Então, vamos lá. Use case, vídeo, criar o getVideo, loader, getVideo, ok. Esse getVideo, a gente vai ter um input, primeiramente, é, vamos começar pelo output.

**[00:47]** Agora, o output vai ser bem parecido com o nosso createVideoOutput, aqui, createVideoOutput. Por enquanto, a gente vai fazer uma cópia dele, só para o nosso teste passar, para ficar tudo certinho. Aí, depois, a gente vai criar, né, vai fazer um refactoring para esses dois caras usarem o mesmo output. A gente criou o comum, igual a gente fez nos últimos momentos. Esse aqui é o getVideo, getVideoOutput. Yes, getVideoOutput. Deixa eu só ver se ele não zoou o nosso createVideoOutput, porque, às vezes, ele faz isso. createVideoOutput. É, zoou. Aqui é createVideoOutput. Tchã, tchã, tchã.

**[01:32]** createVideoOutput. Ok. Deixa eu só ir aqui no nosso createVideo. Ele também vai ter mudado aqui, ó, para get, ok. E aqui. Beleza? O nosso input do createVideo, provavelmente, ele também vai ter zoado. Beleza, então, voltamos tudo ok. Agora aqui, de fato, o getVideoOutput. Bom, por hora, ele vai ser exatamente isso mesmo, exatamente igual. Vamos aqui pegar também, então. Vamos focar aqui no get, né. Agora, a gente vai criar o nosso getVideoInput. Vamos lá. Add. New class, por enquanto a gente põe class aqui, mas na verdade é só um record, vamos ver se tem um record aqui.

**[02:21]** Record. É, o record nem aparece aqui ainda, mas boa. Vai ser o nosso getVideoInput, ok. Deixar como class mesmo, getVideoInput, assinar. Belezinha. Vou deixar esses caras aqui. Quebrar aqui. Esse cara vai ser public. Public class getVideoInput, ok. Esse cara é só para a gente colocar aqui, né. Na verdade, esse cara vai ser um record. Vamos lá, record. E ele vai receber o ID, né, então. Vem aqui. Video, né.

**[03:06]** VideoID. E ele vai me apresentar o request do mediator, né. Que aqui vai ser o getVideoOutput. Ok. Deixa eu trazer ele. GetVideoOutput, ah tá. Que não é getVideoOutput? Tem que mudar a namespace desse cara. GetVideo. Ok, vamos voltar aqui. Então agora é para ele já encontrar, encontrou. Então já temos aí o get, já temos o output também. Vamos criar a nossa interface. Na verdade não é a interface, mas vamos lá. E aqui vai ser i getVideo, ok. i getVideo.

**[03:55]** Um interno aqui, mas a gente pode colocar public mesmo. Vamos lá, i getVideo, né. O nosso getVideo aí. Ele vai implementar o i requestHandle. RequestHandle. E esse requestHandle com o getVideoInput, getVideoInput e o getVideoOutput. getVideoOutput. Esses dois caras. E aí a gente já tem as definições que a gente precisa. Eles estão aqui, né. A gente não precisa escrever nenhuma nova definição no contrato aqui. Então, perfeito. A gente já tem o i getVideo. Agora vamos de fato fazer o nosso getVideo, né. Ok. getVideo.

**[04:40]** Esse getVideo aqui. Ele vai implementar o nosso i getVideo. Criar a interface. Esse cara pode ser public, né. Que a gente vai indentar ele lá pela camada mais externa. Ok. Aqui a gente já sabe que vai ser um instance esse cara. Enquanto está jogando o exception mesmo. Bom, a gente já sabe que esse cara vai ter repositório. Então, private, read-only. Aqui. VideoRepository. E VideoRepository. A gente pode colocar aqui Repository. Repository. Por enquanto ele não tem nada, né. Vamos criar o construtor aqui, recebendo esse cara. GenerateConstructor.

**[05:26]** Beleza. Geramos aqui o construtor. A gente pode até colocar uma expression, né. Porque por enquanto vai ser só ele. E aí vai receber o repositório aqui. Pela independência. E boa. E vai executar, né. Beleza. Aqui no nosso handle a gente tem o input. E tem esse carinha, né. Então, já tendo o repositório. Eu vou fazer o repository. Repository.get. E aí eu passo aqui no get o nosso input, né. Que na verdade está request. Mas a gente renomeou para input. Para fazer mais sentido. De arquiteto, né. Apesar que é só o nome também. Não muda nada. InputVideoID. E além do InputVideoID. Opa. InputVideoID. A gente passa o cancellation token que a gente recebeu aqui. Cancelation token. Ok. Esse cara ele vai ter que ter uma await, né. var video igual.

**[06:13]** Dá uma await nesse cara. E aí o return vai ser um return aqui. E aí a gente pega o nosso get video output.from video. E passa o video. Então ele vai retornar, né. Ele pegou esse cara e vai mapear para o nosso output. E retornar. Bom, em tese é isso aí. É para o nosso teste estar passando. Vamos fazer o teste. Vamos vir aqui. Vamos fazer o teste lá do nosso get video primeiro aqui, né. get video run. Vamos ver. Opa. Está faltando algo aqui, né. Type for fix. Create video. Create video input.

**[06:59]** O cara abriu, aliás, a type. Opa, vamos ver o que aconteceu aqui. Create video. E create video. Ah, tá. Naquela hora que eu renomei ele vai ter zoado aqui a interface. Get video. Na verdade, create video input, né. É, ctrl-c e ctrl-v não é uma boa ideia, não. Próxima vez é melhor descrever, né. Foi facilitar ali, mas ele acabou zoando bastante, né. Do create video até. Outro item aqui que zoou. Vamos ver o que que é. Nossa, get video output. Get video output.

**[07:44]** Teve bastante get video output aqui. Vamos só pegar esses caras aqui. Aqui no get mesmo, né. O que ele está reclamando? Ah, tá. Aqui é que acho que faltou o salto, se a gente acertar. Belezinha. Vou tentar mais uma vez. Tchã, tchã, tchã. Vamos ver. Estou dando. Ah, que boa. Passou, passou bonitinho, então. Já deu tudo certo. Pegou, retornou, belezinha, né. Bateu aqui tudo que a gente estava testando, bateu.

**[08:31]** Só para a gente garantir aqui, por exemplo, vamos aqui colocar o title sendo vazio. Só para ver que realmente o teste está passando aqui e está certinho, né. Porque a gente nenhuma vez quebrou o teste aqui, né. Nenhuma vez o verde e vermelho, né. Não estava nem buildando. De repente buildou e já passou. Só para a gente garantir que o teste realmente está fazendo aqui, passando aqui, verificando. Vamos forçar ele quebrar. Boa, né. Ah, o title. Ia ser nada, mas veio ali, né, um title. É, veio um title muito, bem diferentinho aqui, né. Um tamanho de 100. Realmente, esse title aqui veio bem diferente mesmo, né. Bem até estranhozinho.

**[09:18]** Mas boa. Então, belezinha, né. Está gerando. Está gerando aqui. Por exemplo, eu vi que o title foi o que eu passei. Foi o que retornou aqui e criou. Aqui o verify também verificou que realmente chamou o carinha que a gente havia colocado ali. Bom, então é isso, né. O teste está feito. Aí na próxima aula a gente parte para fazer um refactoring. Tanto aqui do nosso teste, né, quanto do create video. Ah, tá. Provavelmente foi isso aqui que aconteceu da outra vez, né. Eu fiz ele quebrar só para testar. Por isso que esse aqui deve estar quebradinho. Mas vamos só ver aqui. Só deixar ele passando. Vamos esperar. E aí testar esse de cima também para garantir que continua tudo ok. Em ambos. Vamos lá. Passando. Vamos ver o create video aqui que está com esse carinha aqui quebrando. Passou tudo.

**[10:07]** Acerto esse, né. Expect an invocation to walk exactly two times. But zero times. Zero times. Contains path. Ah, engraçado. Ele está falando que naquele teste lá ele não... Vamos só revisar esse cara. Bom, na verdade, né. Essa aula aqui a gente fecha porque o teste deu certo. O teste que a gente estava testando ali do get video deu certo. Na próxima aula a gente pega esse carinha aqui só para fazer um fix nele. Que provavelmente algo passou na última aula. Mas boa. Muito obrigado por estar comigo nesta aula. E até a próxima. Abração. Valeu.

---

← [Testando o caminho feliz do GetVideo](../m16-videos-use-cases/f336-m16-a53-testando-o-caminho-feliz-do-getvideo.md) · [Refactoring criando o VideoModelOutput](../m16-videos-use-cases/f336-m16-a55-refactoring-criando-o-videomodeloutput.md) →
