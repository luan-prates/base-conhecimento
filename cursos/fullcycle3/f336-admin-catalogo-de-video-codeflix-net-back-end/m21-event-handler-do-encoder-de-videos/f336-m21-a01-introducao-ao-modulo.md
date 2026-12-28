---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Event Handler do Encoder de Vídeos"
aula: 1
titulo: "Introdução ao Módulo"
duracao: "04:52"
status: transcrita
conteudo_id: 11188
video_id: "2aab2465-d3a0-468c-8f25-9213074762ce"
temas: []
---

# Introdução ao Módulo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Event Handler do Encoder de Vídeos](f336-m21-event-handler-do-encoder-de-videos.md)

← [Testes manuais utilizando o Swagger](../m20-videos-api-interface-adapters/f336-m20-a38-testes-manuais-utilizando-o-swagger.md) · [Testes unitários da atualização do status da mídia em caso de erro](../m21-event-handler-do-encoder-de-videos/f336-m21-a02-testes-unitarios-da-atualizacao-do-status-da.md) →

## Transcrição

**[00:00]** Olá pessoal, sejam muito bem-vindos a mais um módulo do nosso curso. Bom, em alguns módulos anteriores nós trabalhamos com o Domain Events, e ali nós criamos um Message Producer, e esse Message Producer, ele é responsável por enviar uma mensagem para o RabbitMQ sempre que o usuário realiza o upload de uma mídia de vídeo, dessa forma o serviço de encoder, ele é notificado que este evento aconteceu, então ele realiza o download dessa mídia, realiza o processamento que ele precisa realizar, salva o arquivo processado em um outro diretório, então ele nos envia uma mensagem dizendo que o arquivo foi processado e informando também o diretório onde o arquivo processado está. Bom, nós já temos a parte que envia as mensagens para o RabbitMQ, a parte que notifica o serviço de encoder, porém nós não temos nenhum consumidor que está ouvindo a esses eventos do serviço de encoder, e é isso que nós faremos nesse módulo pessoal, nós criaremos esse consumidor, e o serviço de encoder ele irá nos notificar também através do RabbitMQ, assim como nós produzimos uma mensagem no RabbitMQ para que então o serviço de encoder seja notificado, o serviço de encoder produzirá uma mensagem no RabbitMQ para que nós sejamos notificados, certo?

**[01:16]** Eu trouxe aqui para vocês qual que será o padrão de retorno de mensagem pelo encoder, então todas as mensagens que o encoder nos enviará terá esse mesmo padrão. Em caso de sucesso nós receberemos um ID, esse ID ele identifica o processamento pelo encoder, ele não significa muita coisa para a gente, nós teremos aqui o output bucket path, que é o bucket onde o arquivo processado foi salvo, certo? Nós teremos um campo status, e esse campo ele virá sempre com a palavra completed, dizendo aqui que o processamento foi concluído com sucesso, nós teremos também o campo vídeo pessoal, e no campo vídeo nós teremos o encoded video folder, que é a pasta onde o arquivo foi salvo após o processamento, nós teremos também o resource ID, e esse ID é justamente o ID do vídeo, é o ID que nós enviamos quando o usuário faz o upload de uma nova mídia, então dessa forma nós conseguimos associar este evento a um vídeo na nossa base de dados, então esse campo aqui é bastante importante para a gente, e temos também o file path, esse file path é o caminho do arquivo no GCP, porém do nosso lado, é o caminho do arquivo original, certo?

**[02:31]** Nós também não vamos utilizar esse campo, porque nós já temos ele salvo lá na nossa base de dados, o mais importante aqui mesmo é o resource ID e o encoded video folder, nós teremos também um campo error aqui, que estará vazio, esse campo não faz tanto sentido, porém, por algum motivo o serviço de encoder nos enviará este campo com conteúdo vazio. Temos informações também de data de criação e data de atualização, porém, caso aconteça um erro no processamento, o formato da mensagem é diferente, nós teremos uma mensagem em outro formato, e esse formato é o seguinte, nós teremos um campo message, com outros dois campos aqui alinhados, resource ID novamente, o ID do vídeo, conforme eu expliquei para vocês, e o file path, que é o caminho do arquivo original, o caminho do vídeo original.

**[03:18]** Se vocês observarem, o campo message, no caso de um erro no processamento, possui o mesmo formato do campo vídeo em caso de sucesso, a diferença é que em caso de erro nós não teremos encoded video folder, o que faz sentido, já que ocorreu um problema no processamento, portanto, nós não temos um caminho onde o arquivo processado foi salvo, porque o arquivo não foi processado, na verdade, então, nós teremos aqui algo bem similar, em relação ao vídeo e a mensagem, e nós teremos também agora o campo error, porém, agora com motivo do erro, agora nós teremos alguma informação valiosa aqui em relação ao erro, onde nós podemos inclusive logar essa mensagem de erro, então, quando nós estivermos trabalhando com observabilidade, nós podemos listar todos os erros que estão acontecendo no serviço de encoder.

**[04:12]** E é isso, pessoal, bom, quando nós recebemos uma mensagem do RabbitMQ, nós recebemos um array de bytes, antes de desserializar essa mensagem, nós não sabemos se é uma mensagem de sucesso ou de erro, portanto, nós precisamos encontrar uma forma de desserializar essa mensagem, independente de qual seja o seu status, e após desseralizada, nós vamos verificar se é uma mensagem de sucesso ou uma mensagem de erro, então, nós temos muita coisa para fazer ainda, nós temos muito o que aprender, eu estou animado e ansioso para compartilhar o que eu aprendi com vocês, espero que vocês também estejam animados, portanto, nós nos encontramos na próxima aula.

---

← [Testes manuais utilizando o Swagger](../m20-videos-api-interface-adapters/f336-m20-a38-testes-manuais-utilizando-o-swagger.md) · [Testes unitários da atualização do status da mídia em caso de erro](../m21-event-handler-do-encoder-de-videos/f336-m21-a02-testes-unitarios-da-atualizacao-do-status-da.md) →
