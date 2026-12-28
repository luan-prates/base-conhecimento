---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos API - Interface Adapters"
aula: 35
titulo: "Teste dos casos de sucesso do upload do trailler e do mídia principal do vídeo"
duracao: "06:29"
status: transcrita
conteudo_id: 11051
video_id: "41ad1bc0-c988-4292-b96f-8fd5e3a464ae"
temas: []
---

# Teste dos casos de sucesso do upload do trailler e do mídia principal do vídeo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos API - Interface Adapters](f336-m20-videos-api-interface-adapters.md)

← [Teste dos casos de sucesso do upload das imagens do vídeo](../m20-videos-api-interface-adapters/f336-m20-a34-teste-dos-casos-de-sucesso-do-upload-das-imagens.md) · [Teste dos casos de falha no upload de mídias](../m20-videos-api-interface-adapters/f336-m20-a36-teste-dos-casos-de-falha-no-upload-de-midias.md) →

## Transcrição

**[00:00]** Olá pessoal, sejam muito bem-vindos a mais uma aula. E agora nós iremos continuar com os testes end-to-end do endpoint de upload de mídias. Nós iremos agora testar o upload do trailer e o upload do vídeo principal. Beleza? Nós iremos copiar aqui um dos testes que nós criamos na aula anterior. Porque o cenário de teste, os dois cenários de teste que nós iremos trabalhar são bem semelhantes aos que nós já criamos, certo? Nós vamos renomear para upload trailer. Nós vamos trabalhar primeiro com o trailer. E nós precisamos também atualizar o display name. Certo? E aqui, o nosso media type agora será trailer. Vamos só conferir aqui com o nosso vídeos controller. Trailer, beleza. E ao invés de nós pegarmos um get valid image file input, nós iremos pegar um get valid media file input. Beleza?

**[00:57]** Continua sendo uma instância de File Input, na verdade se nós deixássemos aqui como Image File Input funcionaria da mesma forma, porque a nossa aplicação não valida a extensão, não vale o Content Type do arquivo, porém nós vamos deixar aqui para ter um cenário mais real e que faça mais sentido para aquele que está lendo o nosso código, nós vamos deixar aqui um Get Valid Media File Input, até porque esse método ele gera um File Input com a extensão MP4, apesar que O conteúdo do nosso stream é um teste aqui em string mesmo, que é mais fácil de nós testarmos, certo? Beleza, nós vamos referenciar aqui a propriedade trailer. Nós estamos trabalhando com o trailer. Agora nós precisamos também conferir se o filepath do trailer foi atualizado corretamente, de acordo com o expected filename. E o restante permanece exatamente igual. Então assim, nós não temos muita alteração quando nós estamos trabalhando com o trailer.

**[01:52]** É bastante similar ao que nós fizemos para as imagens. E agora nós vamos trabalhar com a mídia principal do vídeo, que seria o vídeo propriamente dito, né? Então nós vamos alterar o nome desse método que nós criamos aqui novo, chamado Upload Video. Nós vamos atualizar também o Display Name. E a diferença aqui agora, pessoal, é que nós precisamos configurar o nosso RapidMQ. Nós vamos trabalhar com o RapidMQ aqui. Então após nós inserirmos a lista de vídeos no banco de dados, nós iremos também chamar a nossa fixture e chamar o método SetupWrappedMq. Dessa forma, pessoal, quando nós finalizarmos a execução desse método, nós teremos no WrappedMq rodando localmente na nossa máquina uma Exchange nomeada de acordo com o que nós temos ali no arquivo de configurações, no AppSettings. Nós teremos também a fila VideoCreatedQueue e nós teremos um Binding utilizando a RoutingKey que nós utilizamos lá no nosso MessageProducer entre a Exchange e a fila que nós criamos.

**[02:53]** Certo? Perfeito. Agora nós precisamos aqui o MediaType alterar para vídeo. Nós vamos também alterar aqui no ExpectedFilename para apontar para a propriedade mídia. Perfeito. Vamos também atualizar aqui no VideoFromDB para nós conferirmos se o FilePath da mídia é de acordo com o ExpectedFilename. O restante permanece igual. Porém aqui no final agora, pessoal, nós precisamos de algumas coisas adicionais. Nós vamos precisar de chamar o método readMessageFromReptMQ. Porque nós queremos saber quantas mensagens que ainda restam lá na fila, ou seja, se nós lemos todas as mensagens, que seria uma, porque esse endpoint aqui, uma chamada a esse endpoint fará o upload do vídeo principal, um único vídeo. Então deve haver somente uma mensagem na nossa fila, certo? E nós queremos saber se essa mensagem contém os valores corretos. Esse readMessageFromReptMQ, ele retorna uma dupla, onde o primeiro elemento é um MediaUploadedEvent e o segundo elemento é um AssignedInt, que é a quantidade de mensagens restantes na fila. Então nós faremos aqui a atribuição a... Vamos chamar essa... Esse primeiro valor de event.

**[04:15]** e o segundo valor de remaining messages. Certo. Nós já temos aqui os dois valores, e agora nós vamos verificar o seguinte. O nosso remaining messages, ele deve ser zero. Certo? Nós não queremos que haja nenhuma mensagem a mais na fila. Agora o nosso event, ele não pode ser nulo, should not be nulo. Perfeito. O nosso event deve ter uma propriedade filePath que deve ser igual ao nosso expected filename. Esse é o nome do arquivo salvo no GCP que, portanto, deve também ser enviado no corpo da mensagem lá no ReptMQ, porque o nosso encoder vai ler esse filename aqui e vai fazer o download desse arquivo para realizar o encoder. O encoding, né, o processo de encoding. Nós temos também a propriedade resourceId, que deve ser igual ao vídeo ID. Perfeito. E a outra propriedade que nós temos é o occurred on que não deve ser o valor default. Nós não sabemos exatamente quando o evento ocorreu, quando o evento ocorreu, então nós iremos verificar se não é o valor default. Pessoal, após nós fazermos toda essa validação, nós precisamos também excluir os recursos que nós criamos lá no ReptMQ para garantir que a nossa infraestrutura esteja no estado válido para os próximos testes que nós executarmos. Então é isso, pessoal. Nós já trabalhamos em todo o cenário feliz aqui. Nós temos cinco casos de teste para cada uma das mídias. Nós temos aqui para o vídeo principal um caso de teste onde nós estamos fazendo uma integração com o ReptMQ para verificar se a mensagem foi enviada, para verificar se os dados foram enviados corretamente.

**[06:16]** Então assim, nós temos, se o nosso teste passar, se os testes passarem, nós temos um alto grau de confiabilidade que a nossa aplicação está se comportando da forma esperada. E por hoje é isso. Eu espero vocês na próxima aula.

---

← [Teste dos casos de sucesso do upload das imagens do vídeo](../m20-videos-api-interface-adapters/f336-m20-a34-teste-dos-casos-de-sucesso-do-upload-das-imagens.md) · [Teste dos casos de falha no upload de mídias](../m20-videos-api-interface-adapters/f336-m20-a36-teste-dos-casos-de-falha-no-upload-de-midias.md) →
