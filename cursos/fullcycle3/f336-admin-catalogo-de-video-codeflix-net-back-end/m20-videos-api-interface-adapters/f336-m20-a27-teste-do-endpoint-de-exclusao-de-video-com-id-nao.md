---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos API - Interface Adapters"
aula: 27
titulo: "Teste do endpoint de exclusão de vídeo com Id não cadastrado"
duracao: "04:46"
status: transcrita
conteudo_id: 11043
video_id: "6353b389-eda1-49fc-b380-d11a953f634f"
temas: []
---

# Teste do endpoint de exclusão de vídeo com Id não cadastrado

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos API - Interface Adapters](f336-m20-videos-api-interface-adapters.md)

← [Teste do endpoint de exclusão de vídeo com Id válido](../m20-videos-api-interface-adapters/f336-m20-a26-teste-do-endpoint-de-exclusao-de-video-com-id.md) · [Implementação do endpoint de exclusão de vídeo](../m20-videos-api-interface-adapters/f336-m20-a28-implementacao-do-endpoint-de-exclusao-de-video.md) →

## Transcrição

**[00:00]** Olá pessoal, sejam muito bem-vindos a mais uma aula aqui do nosso curso. E na aula de hoje nós continuaremos a trabalhar com endpoint de exclusão de vídeo. Porém agora nós testaremos o cenário em que o usuário nos envia o ID de um vídeo não cadastrado no banco de dados. Ou de um ID que já tenha sido excluído do banco de dados. E nesse caso nós esperamos que a nossa API retorne um status code 404 com uma mensagem de erro específica. Eu já estou aqui com a classe que nós criamos na aula anterior aberta. Eu irei criar um novo método, um método também assíncrono, chamado Error 404 When Video ID Not Found. Então, o erro 404 quando o ID do vídeo não for encontrado. Nós precisamos definir o Factor Threat, assim como nós fizemos para os demais métodos de teste. Vamos atualizar o Display Name. E aqui nós vamos utilizar como base este Delete Video, bastante semelhante. Nós iremos aqui copiar essas duas linhas de código.

**[00:56]** onde nós geramos esses exemplos de vídeos, inserimos um banco de dados, então nós vamos gerar aqui uma lista de 10 vídeos também, podemos manter, ou podemos colocar uma quantidade melhor, vamos colocar 2 aqui, vamos gerar só 2 exemplos de vídeos, sem problema. E agora nós vamos, nós não vamos criar relacionamentos aqui pessoal, a ideia não é essa, a ideia é nós testarmos quando o ID não existe, então já retorna uma exceção logo em seguida, sem olhar para os relacionamentos, certo? Então nós não precisamos inserir os relacionamentos aqui também, Antes de chamar a nossa API, beleza? Nós vamos gerar uma variável chamada videoID. E nós vamos chamar um guide, newGuide, certo? É um ID aleatório, um ID que, com certeza, não é o ID de nenhum dos vídeos aqui na nossa lista de exemplos. Perfeito, agora nós precisamos chamar a nossa API. Aqui nós vamos copiar esse trecho de código.

**[01:52]** Porém, nós não esperamos mais um simples objeto, nós esperamos um ProblemDetails. Então, todas as vezes que nós temos um erro na nossa API, nós sempre retornamos um ProblemDetails. Beleza? Nós temos aqui já o nosso video ID. E agora nós precisamos verificar o seguinte, que o nosso response não é nulo, assim como nós sempre fazemos. Nós precisamos verificar também o status code do nosso response, que deve ser not found. Nós já temos até aqui uma sugestão do Visual Studio com o Not Found. Nós vamos verificar também, pessoal, que o nosso output não pode ser nulo. Agora nós esperamos que haja informação no nosso output. Nós queremos saber o que aconteceu de errado. Vamos só colocar aqui um ponto de exclamação no response para dizer que nesse ponto o response não é nulo.

**[02:50]** Agora nós vamos verificar aqui no output que é um problem detail se o type está correto. E qual que é o type aqui pessoal? O type que nós temos definido lá no nosso filtro global de exceção é not found para o caso em que o ID não foi encontrado. Vamos colocar um ponto de exclamação aqui também. Perfeito. Agora nós precisamos verificar os detalhes do erro. Qual que é a mensagem de erro que nós estamos recebendo de volta? Vamos lá. E aqui nós podemos conferir no nosso código de onde vem essa mensagem. Vamos olhar aqui no nosso delete video. Nós temos aqui a chamada ao nosso repositório. Vamos olhar como que é a implementação desse delete no nosso repositório. Assim. Aqui no delete nós não teremos nenhum problema, né? Nós teremos um problema aqui no get. Porque antes de nós deletarmos, nós precisamos obter a instância desse vídeo. Então nós vamos olhar aqui no get.

**[03:50]** A implementação. E nós temos que quando o vídeo não é encontrado, temos uma exceção sendo lançada e a exceção é vídeo, se o respectivo ID not found, não encontrado. Então nós vamos copiar essa mensagem de erro e nós vamos colar aqui na nossa verificação. E esse ID, no caso, é o vídeo ID. Bom, pessoal, e é isso. Nós já temos aqui os três cenários de teste. Não consegui enxergar, no momento, um outro cenário. Nós iremos criar o endpoint na próxima aula e aí quando nós executarmos, se nós tivermos algum problema, nós voltamos aqui nos testes e verificamos se nós esquecemos de alguma coisa ou se existe algo de errado no nosso use case, alguma falha na implementação. É até por isso que nós sempre começamos pelos testes e nós sempre garantimos que temos todos os testes para os nossos endpoints. Eu espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Teste do endpoint de exclusão de vídeo com Id válido](../m20-videos-api-interface-adapters/f336-m20-a26-teste-do-endpoint-de-exclusao-de-video-com-id.md) · [Implementação do endpoint de exclusão de vídeo](../m20-videos-api-interface-adapters/f336-m20-a28-implementacao-do-endpoint-de-exclusao-de-video.md) →
