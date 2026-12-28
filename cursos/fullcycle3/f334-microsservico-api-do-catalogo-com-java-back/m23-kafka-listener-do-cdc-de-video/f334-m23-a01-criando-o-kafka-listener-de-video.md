---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Kafka listener do cdc de video"
aula: 1
titulo: "Criando o kafka listener de video"
duracao: "14:48"
status: transcrita
conteudo_id: 12683
video_id: "9d545c37-8531-43e2-a45f-00f91f693242"
temas: []
---

# Criando o kafka listener de video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Kafka listener do cdc de video](f334-m23-kafka-listener-do-cdc-de-video.md)

← [Testes integrados do getbyid do rest client de video](../m22-rest-client-de-video/f334-m22-a02-testes-integrados-do-getbyid-do-rest-client-de.md) · [Testes de regressão do kafka listener de video parte 1 correção de bugs pequenos](../m23-kafka-listener-do-cdc-de-video/f334-m23-a02-testes-de-regressao-do-kafka-listener-de-video.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula. E bom, na aula de hoje a gente vai fazer o CDC, o Kafka Listener do CDC de vídeo. E também já fazer os testes se der tempo. Então, bora lá. Vamos começar aqui mexendo no Application YAML. Vamos fazer a configuração do Kafka primeiro. Então a gente tem aqui o dos gêneros, vamos duplicar e colar aqui para ter o do vídeos. Offset earliest, concurrency 1, Kafka Distance Generous, que aqui é vídeos, a gente vai ouvir aqui o tópico de vídeos, catálogo service, maxattempts 4. Show de bola, deixa eu verificar se tem mais algum lugar aqui que a gente precisa mexer, mas eu acho que é isso mesmo. Beleza, aqui também nada de mudanças, né? Não, é isso mesmo. Então, show de bola.

**[01:08]** Agora a gente vai lá no main, vamos no Kafka, a gente tem três, vamos criar mais um aqui, vou copiar e colar o de genre e vou chamar de video, video, video. Genre event, a gente vídeo vídeo é genre event a gente vai ter a mesma coisa mas aqui pra vídeo então deixa eu fazer um copy desse cara aqui no models vídeo event id beleza deixa eu substituir aqui por vídeo event e aqui vai ser vídeo message type bom vamos lá onde é genre client na verdade é vídeo client aqui a mesma coisa vídeo client eu vou mudar o parametro também para video client.

**[02:05]** Onde é save genre é na verdade save video use case, e aqui eu vou mudar para save video use case e também vou mexer no parametro ali. E onde é o delete genre é delete video use case é... não cancela, cancela quero só mudar isso aqui, deixa eu até dar um ctrl z pra garantir que ele ah, olha, já ia dar ruim ali, já ia mudar eu não quero mudar, eu quero só delete video use case, boa, agora sim e é esse aqui delete video use case e também posso mudar aqui o parâmetro, então beleza, adequado cá fica a lista, cá fica consumers, aqui tudo vai virar videos e aqui também vídeos topic strategy vai continuar a mesma coisa receiveMessage a mesma coisa vai converter a mensagem que está vindo para vídeo message payload operation e se for deleteVideoInput, se não a gente vai buscar o videoOfId, vamos gerar um saveVideoInput, cadê o video input?

**[03:35]** Está aqui embaixo, e ele é bem grande na verdade, então eu vou converter isso aqui para uma lambda function to video to useCaseInput só que eu vou fazer assim, diz ao invés dessa maneira porque daí eu consigo receber o vídeo DTO como parâmetro e retornar aqui esse cara e aí o function vai ser criado automaticamente, show de bola, static DTO. DTO.id e aqui tem um milhão de outras coisas deixa eu ir lá no teste save video use case test, porque daqui com certeza a gente deve conseguir pegar deixa eu ver aqui, acho que vai ser mais fácil vou pegar esses caras e vou colocar aqui um quebra de linha e vou mudar isso aqui tudo para DTO, DTO, Year Launched, Categories IDs, Cast Members IDs e Gêneros IDs.

**[05:10]** Categories, Cast Members, Gêneros, Created At, Updated At, Created At, Updated At, beleza, Rating, Launched, opa, Created At, Updated At, Rating, OpenPublished, beleza, isso tá certinho. To useCase, deixa eu ver o que tá reclamando, ah tá, porque tá como estático aqui. Beleza, é isso, então o listener é isso, né? Facinho. Agora, vamos fazer o seguinte, vamos lá e vamos criar um teste para ele. Então, aqui dentro de Kafka, vou copiar o do gênero e vou só substituir para vídeo.

**[05:57]** E aqui vai ser delete video use case. Delete video use case. delete video use case, save video use case, save video use case, video e vídeo listener vídeo listener aqui vai ser vídeos e aqui é opa, vídeo topics show de bola, e o metadata, tá vendo porque é muito bom quando você faz um teste de boa qualidade garantindo tudo porque daí você até pode copiar e colar ele vai ficar até mais fácil para as mudanças subsequentes, mas claro copiar e colar sempre tem seus motivos de preocupação tem que saber o que está fazendo. Teste Video Topics, beleza, vai gerar esses vídeos, show de bola. Given an invalid response from handler, should we try until it goes to DLT?

**[07:08]** Então, esses caras aqui são vídeos. Aqui, categoria, categoria event, categorias, aulas, aulas event, delete, countdown countdown, nossa acho que isso aqui até passou em várias dimension aqui, vídeos, system design, sd vou chamar de, não event system design ev system design ev aqui vai estourar, a gente vai ver garantia que passou aqui certinho producer, video topics, espera um minuto, metadata, show de bola given update operation when process goes ok should end the operation.

**[08:05]** Então, na verdade, até esse given and then está escrito de maneira meio equivocada, porque o given na verdade é um statement daquilo que está o estado atual do sistema, o pré-estado. o estado atual do sistema ou pré-estado. Então, given vídeo given value vídeo when update operation process goes ok should then should end the operation beleza vamos lá, videos, systems, ai não, vou pegar o mais fácil aqui, golang golang, golang, golang ev golang ev, golang ev aqui vai ser golang e aqui vai ser save video use case.

**[09:10]** Video DTO from goleng. Esse cara não existe mas a gente pode criar aqui. Opa pera aí, porque que tá? Ah, video event. Esse cara aqui vai ser a partir de um video event. Mas, na verdade, não é do video event, é a partir de um vídeo. A partir de um vídeo. Beleza, agora sim. vídeo beleza agora sim e aí vídeo e eu vou até pegar lá do nosso querido video listener é isso aqui eu vou colocar aqui video detail return new video detail aqui. Video Detail, Return New, Video Detail, vou colocar esse cara aqui.

**[10:10]** Boa, a diferença aqui é Launched Edge, Categories, Cast Members,Gêneros.vali O duration aqui na verdade é description, lautedAt, rating, depois duration, Rating é o GetName E esses caras aqui, a gente precisa de um diferente de NULL dois pontos, NULL MayProduceNewPointer, ah tá, esse cara não pode ser diferente de nulo.

**[11:05]** CreatedJet também não vai ser diferente de nulo, também não vai ser diferente de nulo, aqui o CreatedJet estão lá embaixo, vamos mover isso lá para baixo, agora sim beleza então vídeo off-id aqui também vídeo off-id goleng id e o save esperando equal reference de um save video use case passando tudo isso aqui basicamente a diferença aqui é launch edge, categories, cast members, gnews, esse ta invertido com getValue toString toString ah tá beleza, agora sim show de bola given createOperation bom, createOperation vai ser basicamente a mesma coisa aqui vou trazer esses aqui pra baixo também mudar ali só o create e a diferença é que

**[12:54]** aqui é nulo, aqui é o before, no before é nulo, não tinha nada, aqui é goleng save video use case aqui video dto from goleng video of id goleng id e aqui save video use case show de bola então vou rodar E vamos ver se passa bonitão. Beleza, teste do retry, ele demora um pouquinho mesmo

**[14:34]** E show de bola, então todos os testes passaram corretamente Estamos a um passinho de terminar esse projeto Show de bola, vejo vocês na próxima aula

---

← [Testes integrados do getbyid do rest client de video](../m22-rest-client-de-video/f334-m22-a02-testes-integrados-do-getbyid-do-rest-client-de.md) · [Testes de regressão do kafka listener de video parte 1 correção de bugs pequenos](../m23-kafka-listener-do-cdc-de-video/f334-m23-a02-testes-de-regressao-do-kafka-listener-de-video.md) →
