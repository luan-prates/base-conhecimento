---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos API - Interface Adapters"
aula: 23
titulo: "Teste do endpoint de atualização de vídeo para Id não cadastrado"
duracao: "04:25"
status: transcrita
conteudo_id: 11039
video_id: "adaaf10c-59b5-4ef6-9b6a-fb42b59a7039"
temas: []
---

# Teste do endpoint de atualização de vídeo para Id não cadastrado

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos API - Interface Adapters](f336-m20-videos-api-interface-adapters.md)

← [Teste do endpoint de atualização de vídeo com relacionamentos](../m20-videos-api-interface-adapters/f336-m20-a22-teste-do-endpoint-de-atualizacao-de-video-com.md) · [Teste do endpoint de atualização de vídeo com informações inválidas](../m20-videos-api-interface-adapters/f336-m20-a24-teste-do-endpoint-de-atualizacao-de-video-com.md) →

## Transcrição

**[00:00]** Olá pessoal, sejam muito bem-vindos a mais uma aula aqui do nosso curso. E na aula de hoje nós iremos testar o cenário em que o usuário nos envia um ID inválido ou um ID que não existe, que não está cadastrado no nosso banco de dados. Portanto, a nossa API deve retornar no erro 404 e deve retornar também uma mensagem explicitando qual foi o problema, qual foi o erro. Beleza? Nós iremos, portanto, criar um novo método na classe de teste que nós estamos trabalhando, um método assíncrono, retorno uma task chamada error 404 when video id not found beleza, nós iremos aqui copiar o factured rate do método que nós criamos na aula anterior que é basicamente o mesmo, a única coisa que vai mudar é o display name, certo? pessoal, pra nós testarmos esse caso aqui específico, nós precisamos Ou, na verdade, não necessariamente. Nós podemos ter vídeos cadastrados no banco de dados e aí qualquer ID que nós enviarmos com certeza não estará cadastrado, com certeza não existirá porque a nossa tabela está vazia. Ou então nós podemos inserir uma lista de vídeos, como exemplo, e então enviar um ID que não faz parte dessa lista. E eu gostaria de testar esse cenário porque é um cenário mais próximo do real. É um cenário que nós teremos no nosso dia a dia, na nossa aplicação.

**[01:29]** Beleza? Então nós iremos criar uma lista de vídeos. Nós não iremos trabalhar com os relacionamentos aqui, não tem necessidade. Nós poderíamos, porém, não faz muito sentido. Nós vamos aqui simplesmente criar uma lista de exemplos, assim como nós criamos para os demais casos de teste. E nós iremos chamar a nossa feature, nossa video persistence, para inserir essa lista de example videos. Beleza? Então já temos aqui o background. para o nosso caso de teste. E agora nós iremos criar um input. Nós precisamos de um input aqui. Nós iremos criar assim como nós criamos para o caso de teste anterior, porém aqui nós não teremos os relacionamentos. Uma outra coisa que nós precisamos é de um ID que não esteja nessa lista de exemplos. Então nós iremos simplesmente criar um novo guide. Dessa forma nós garantimos que esse ID é diferente de todos os outros que nós criamos. Perfeito. Dado que nós temos essas duas informações, o ID e o Input, nós podemos chamar o nosso API Client. Vamos aqui copiar esse trecho de código onde nós fazemos a chamada da nossa API. Nós iremos só alterar o TargetVideo para VideoID. Perfeito. E agora nós vamos validar o Response e o Output. Pessoal, essa validação é exatamente igual a validação que nós fizemos lá no endpoint de busca de vídeo pelo ID, quando o ID não é encontrado. Então, vamos utilizar como base, como referência esse caso de teste. Vamos lá, getVideoApiTest. Vamos até o método error 404 quando o ID não for encontrado. E aqui nós temos as validações. O response não deve ser nulo. O status code retornado no response deve ser igual a not found, 404. O output também não deve ser nulo.

**[03:25]** O tipo do erro deve ser not found e o detalhe do erro deve ser vídeo. O ID do vídeo, not found. Beleza? Nós vamos copiar esse trecho de código aqui e vamos colar aqui no nosso método, no método que nós estamos testando de atualização de vídeo quando o ID não é encontrado. Porém, ao invés de nós serializarmos o nosso response para um teste API response, nós precisamos serializar para problem details. Talvez que esse é o tipo retornado em casos de erro. Vou ajustar aqui a formatação. Beleza. Ao invés de exemplo videoID, nós iremos colocar videoID, que é o nome da variável que nós definimos para o ID que não foi encontrado. Pessoal, quanto ao cenário de erro em que o usuário nos envia um ID inválido, um ID que não existe no banco de dados, nós precisamos testar exatamente isso. Espero que vocês tenham gostado.

**[04:23]** Vejo vocês na próxima aula.

---

← [Teste do endpoint de atualização de vídeo com relacionamentos](../m20-videos-api-interface-adapters/f336-m20-a22-teste-do-endpoint-de-atualizacao-de-video-com.md) · [Teste do endpoint de atualização de vídeo com informações inválidas](../m20-videos-api-interface-adapters/f336-m20-a24-teste-do-endpoint-de-atualizacao-de-video-com.md) →
