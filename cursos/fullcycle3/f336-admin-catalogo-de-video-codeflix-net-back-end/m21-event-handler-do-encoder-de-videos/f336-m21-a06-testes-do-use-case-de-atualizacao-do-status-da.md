---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Event Handler do Encoder de Vídeos"
aula: 6
titulo: "Testes do use case de atualização do status da Mídia - Parte 3"
duracao: "05:57"
status: transcrita
conteudo_id: 11193
video_id: "03f1fd64-b3be-4469-bdeb-4d3d2ee636fb"
temas: []
---

# Testes do use case de atualização do status da Mídia - Parte 3

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Event Handler do Encoder de Vídeos](f336-m21-event-handler-do-encoder-de-videos.md)

← [Testes do use case de atualização do status da Mídia - Parte 2](../m21-event-handler-do-encoder-de-videos/f336-m21-a05-testes-do-use-case-de-atualizacao-do-status-da.md) · [Use case de atualização do status da Mídia](../m21-event-handler-do-encoder-de-videos/f336-m21-a07-use-case-de-atualizacao-do-status-da-midia.md) →

## Transcrição

**[00:00]** Olá pessoal, sejam muito bem-vindos a mais uma aula do curso. Nós iremos nessa aula continuar com os testes do nosso Use Case Update Media Status. E nesse cenário específico nós iremos verificar qual é o comportamento esperado do Use Case quando, por algum motivo qualquer, o serviço de encoder nos envia um status inválido, um status diferente de Completed ou Error. Então o nosso serviço de encoder nunca deve nos enviar algum status diferente desse. Se por algum motivo de erro em algum deploy, lá no serviço de encoder, onde foi alterada essas constantes, o serviço de encoder nos enviar um status diferente, nós então temos que lançar uma exceção. Nós iremos lançar a exceção do tipo Entity Validation Exception para esse cenário específico. Bom, nós faremos o seguinte, nós copiaremos o método que nós criamos na aula anterior e nós colaremos aqui na mesma classe, nós vamos renomear para HandleWhenInvalidInput. Beleza. Nós vamos alterar o display name do nosso effect. Nós precisamos do exemplo vir, da mesma forma como nós fizemos para os casos anteriores. E agora nós precisamos, ao invés de um GetFailedEncodingInput, nós precisamos de um GetInvalidStatusInput. Nós vamos pedir para o Visual Studio implementar esse método para nós. Vamos navegar até a implementação. Nós precisamos alterar a assinatura do método para Public e retornar um UpdateMediaStatusInput. E nós vamos renomear ID para IDVideo, ou VideoID melhor dizendo. E nós vamos alterar a implementação para

**[01:43]** retornar um NewUpdateMediaStatusInput. Só que ao invés de nós retornarmos aqui Error ou Completed, nós vamos retornar, por exemplo, Processing. Processing é o status da mídia quando nós acabamos de enviar essa mídia lá para o serviço de encoder utilizando o RaptMQ. O outro status que nós temos é o status de Pending. Então no momento em que nós criamos uma mídia, porém nós ainda não enviamos a mídia para o serviço de encoder utilizando o RaptMQ, nós definimos o status como Pending. Nós vamos deixar aqui como Processing mesmo. Ambos os status são inválidos para esse use case com o qual nós estamos trabalhando. Nós vamos deixar um ErrorMessage aqui. Nós não vamos utilizar essa propriedade, mas nós podemos deixar essa propriedade setada. Bom, nós iremos agora com esse Input InvalidStatus aqui que nós criamos. Nós vamos utilizá-lo. Nós vamos configurar o VideoRepository da mesma forma, então nós não precisamos alterar nada. Quando nós chamarmos o método Get passando o ExampleVideo.id, nós esperamos retornar esse ExampleVideo. Certo? Agora nós não teremos mais um Output no retorno dessa chamada. Como nós não temos esse Output, nós vamos remover todas as validações. Nós não precisamos dessa validação do Output.

**[03:02]** O status da mídia e o EncodedPath da mídia nós não precisamos validar porque ele não deve ser alterado, então nós vamos deixar aqui. Ou nós podemos fazer o seguinte, né? Vamos melhorar aqui, vamos colocar no Expected, no ExpectedEncodedPath, que vai ser o ExampleVideo.mídia.EncodedPath. É o valor original, não deve ser alterado e da mesma forma para o status, que será o ExampleVideo.mídia.status, certo? Então nós vamos ter essas duas variáveis aqui, onde nós validaremos se o status é igual ao ExpectedStatus. E o EncodedPath should be ExpectedEncodedPath. Vamos só renomear aqui a variável para colocar o nome correto.

**[03:55]** Perfeito! Como eu disse para vocês, nós não temos um Output, então nós vamos remover essa parte aqui. Vamos deixar um Await, porque esse método é assíncrono. Agora nós vamos criar uma Action e essa Action será uma chamada assíncrona do nosso UseCase. Agora com essa Action definida, nós conseguimos fazer o seguinte. Action should throwAsync um EntityValidationException e com uma mensagem, vou colocar aqui o WithMessage. Vamos definir também uma variável para essa mensagem que nós esperamos. Vou colocar aqui ExpectedErrorMessage, que será MediaStatus, ou melhor, vamos colocar aqui InvalidMediaStatus.

**[04:55]** Perfeito! E nós vamos verificar se a nossa Action, ela lança esse EntityValidationException com a mensagem InvalidMediaStatus. Nós precisamos só colocar um Await aqui, porque essa chamada é assíncrona. E bom, nós precisamos verificar se o nosso VideoRepository é utilizado, chamando o método Get, passando o exemplo VideoID. Porém aqui o nosso Update não pode ser chamado, né pessoal? Nós precisamos lançar a exceção antes de atualizar o vídeo. Então nós vamos definir aqui que ao invés de ser chamado uma vez, esse método nunca deve ser chamado. E a mesma coisa para o UnitOfWork, não tem uma transação a ser comitada, então nós vamos colocar aqui Times.never. E é isso pessoal, o cenário de teste que eu havia pensado para esse UseCase são exatamente esses três.

**[05:45]** Então na nossa implementação que será feita na próxima aula, nós vamos criar todo o nosso código baseado nesses três cenários de teste. Eu espero que vocês tenham gostado, vejo vocês na próxima aula!

---

← [Testes do use case de atualização do status da Mídia - Parte 2](../m21-event-handler-do-encoder-de-videos/f336-m21-a05-testes-do-use-case-de-atualizacao-do-status-da.md) · [Use case de atualização do status da Mídia](../m21-event-handler-do-encoder-de-videos/f336-m21-a07-use-case-de-atualizacao-do-status-da-midia.md) →
