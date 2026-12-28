---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Projeto prático - Python ( Back-end )."
modulo: "Domain Events"
aula: 9
titulo: "Teste manual do sistema"
duracao: "05:19"
status: transcrita
conteudo_id: 12869
video_id: "16b027b1-d834-42bb-af0e-402373fbd4dc"
temas: []
---

# Teste manual do sistema

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Projeto prático - Python ( Back-end ).](../f341-projeto-pratico-python-back-end.md) › [Domain Events](f341-m14-domain-events.md)

← [RabbitMQ Consumer](../m14-domain-events/f341-m14-a08-rabbitmq-consumer.md) · [Desafio: Teste End-to-End para Eventos](../m14-domain-events/f341-m14-a10-desafio-teste-end-to-end-para-eventos.md) →

## Transcrição

**[00:00]** Pessoal, vamos então testar toda essa nossa integração, finalmente. Vamos publicar, ou melhor, vamos fazer o upload de uma mídia para o nosso Entidade Vídeo, tá bom? Vamos verificar que uma mensagem foi publicada aqui no nosso WebGMQ, inclusive você vai perceber que eu deletei as filas dele, justamente para garantir que a gente está num estado limpo. E aí a gente vai fazer o upload, vai verificar que essa mensagem chegou aqui, vai publicar uma mensagem simulando aquele nosso encoder, e por fim, vai verificar que a nossa mídia foi processada. Então a gente vai fazer esse fluxo manual para a gente entender como funciona esse nosso projeto, finalmente, publicando e recebendo eventos. Então eu vou estar utilizando o Django Admin para facilitar a gente visualizar essas coisas, como por exemplo aqui, eu tenho um vídeos, e você vai ver que eu tenho esse aqui, C970, que ele está registrado direitinho, com categorias, com gênero, com Cast Member, mas não tem vídeo nenhum associado a ele.

**[00:53]** Então a primeira coisa que eu vou fazer é verificar que o nosso servidor está rodando, vamos lá. Estou rodando aqui o nosso servidor, vou inicializar o nosso consumer, Start Consumer, beleza, inicializou o nosso consumer. Nesse momento a fila do consumer já deve ter sido criada, vamos até verificar isso lá. Olha só, vídeos converted foi criada, beleza, a do nosso vídeos.new ainda não foi criada porque ela só é criada quando a gente efetivamente envia um evento. Então eu vou fazer um patch, tá bem, então a gente vai fazer aquela requisição na API lá para o nosso use case de upload vídeo, vamos ver, 200, ok, o que eu espero que aconteça como efeito colateral disso, que o nosso vídeo aqui agora tem uma mídia, uma mídia associada a ele, olha só o Audio, Vídeo, Mídia, Object aqui, eu espero que ela não esteja processada, então vamos olhar aqui, qual que era, eu esqueci de ver o número, F98, então a F98, Audio, Vídeo, Mídia, F98, essa primeira, tá pending, perfeito, até agora tudo bem, e uma nova mensagem tem que ter chegada na nossa vídeos.new, já vi que chegou, vamos ver que mensagem foi, vamos ver se foi certinho, em Get Messages, olha só, Resource ID, certinho, C970.vídeo e o File Path, então a partir desse momento nosso vídeo está no estado ok, mas ele ainda não foi publicado, inclusive você pode verificar isso olhando aqui, cadê o nosso vídeo, vídeo, Published, e na verdade está publicado, deixou eu desmarcar isso aqui então, eu já devia ter feito um teste e deixado ele como publicado, beleza, então publicado está falso, a mídia está a mesma, e agora eu vou efetivamente simular

**[02:34]** uma mensagem chegando aqui no nosso RabbitMQ, então eu vou pegar aqui, eu tinha um exemplo de mensagem em algum lugar, nossa, opa, fiz alguma besteira aqui no repositório, beleza, vamos voltar aqui para o nosso consumer, e vou pegar essa mensagem de exemplo aqui, tá bom, é um JSON, e eu vou jogar lá no nosso RabbitMQ e vamos ver o que acontece, filas, tem que ser na fila certa, no Converted, então essa parte aqui é como se o nosso encoder estivesse fazendo, olha só, completando esse vídeo, e eu vou dar uma Published Message, vamos publicar e vamos ver os nossos logs, olha só, aqui é o log do nosso servidor, o nosso consumer, ele falou que iniciou, ele falou que recebeu essa mensagem e que chamou o Use Case Process Audio Vídeo Mídia Input, e não deu erro nenhum, então a princípio parece que foi tudo bem, e aqui no nosso caso, nosso servidor Django só fez aquela requisição própria do Django Admin, tá bom, mas nada aconteceu com ele, porém, se a gente olhar o estado do nosso Video Object agora, vamos atualizar, atualizei a página, você vê que o Published agora está marcado, e por que ele está marcado?

**[03:43]** Porque ele tem uma Vídeo Mídia associada, aqui é a DCB81 agora, Audio Vídeo Mídia, DCB81, associada a ele com a Raw Location, com a Encoded Location, e o status agora dela está completo. Então perceba que o ID dela vai sim ter mudado, por quê? Porque a gente criou um novo Value Object quando a gente atualizou a nossa Vídeo Mídia, tá bom, então a gente criou um novo objeto realmente, deleta aquele antigo e criou um novo quando a gente faz aquele Update, beleza, e o diferencial é realmente que agora a gente tem aqui o Encoded Location e o nosso status está completo. Pessoal, esse é um fluxo inteiro que a gente fez aqui do nosso, nossa aplicação enviando a mensagem para o Encoder, e do Encoder enviando a mensagem para a nossa aplicação.

**[04:29]** Então pessoal, nesse módulo a gente fica por aqui, e eu queria deixar como desafio para vocês, escrever um teste End-to-End para todo esse fluxo, tá bom, principalmente a parte do Consumer, verificar que dado que uma mensagem foi publicada em uma certa fila, a nossa aplicação consegue processar o nosso vídeo, tá bom? Eu deixei esse desafio para vocês, e também, como exercício, deixa eu voltar aqui para o VS Code, e escrever um teste para esse Consumer aqui. E a dica que eu dou para escrever teste para ele, é você escrever um teste para esse OnMessage. Se você perceber, ele é bem independente de toda a infraestrutura em volta desse cara. Então não se preocupe se tem uma conexão ou não, o que importa para ele é que ele recebe uma mensagem que vai vir com bytes, e ele converte essa mensagem para inputs, e chama o nosso Use Case. Então eu deixo esse desafio, e esse exercício para você, e chega de evento por hoje, a gente vai agora partir para o nosso próximo módulo, e eu espero vocês lá.

---

← [RabbitMQ Consumer](../m14-domain-events/f341-m14-a08-rabbitmq-consumer.md) · [Desafio: Teste End-to-End para Eventos](../m14-domain-events/f341-m14-a10-desafio-teste-end-to-end-para-eventos.md) →
