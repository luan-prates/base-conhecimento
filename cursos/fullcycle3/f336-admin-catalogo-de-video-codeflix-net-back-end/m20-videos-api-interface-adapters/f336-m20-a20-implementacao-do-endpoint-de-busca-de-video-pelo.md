---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos API - Interface Adapters"
aula: 20
titulo: "Implementação do endpoint de busca de vídeo pelo Id"
duracao: "05:09"
status: transcrita
conteudo_id: 11036
video_id: "926646eb-02de-4c16-8540-81ca390b1932"
temas: []
---

# Implementação do endpoint de busca de vídeo pelo Id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos API - Interface Adapters](f336-m20-videos-api-interface-adapters.md)

← [Teste do endpoint de busca de vídeo com Id não cadastrado](../m20-videos-api-interface-adapters/f336-m20-a19-teste-do-endpoint-de-busca-de-video-com-id-nao.md) · [Teste do endpoint de atualização de vídeo sem relacionamentos](../m20-videos-api-interface-adapters/f336-m20-a21-teste-do-endpoint-de-atualizacao-de-video-sem.md) →

## Transcrição

**[00:00]** Olá pessoal, sejam muito bem-vindos a mais uma aula aqui do nosso curso. Na aula anterior nós finalizamos o desenvolvimento dos testes end-to-end para o endpoint de busca de vídeo pelo IDE. Nessa aula nós iremos de fato trabalhar na implementação desse endpoint lá no controller de vídeo, beleza? Eu gostaria de mostrar pra vocês aqui antes a mesma implementação, porém para a entidade de gênero. Então nós temos aqui na entidade de gênero, na verdade no controller de gêneros, GemsController, eu acabei de abrir O primeiro método é o método getById. Aqui nós temos que esse método recebe um ID da rota, a partir da rota, então nós temos aqui uma notation, um HTTP get, informando que nós teremos um ID vindo da rota e esse ID precisa ser um guide, certo? Nós vamos receber um cancellation token também, que a gente já recebe do próprio .NET, né? Quando ele recebe a requisição, ele já nos envia um cancellation token também.

**[00:58]** Aqui nós estamos informando que esse endpoint produzirá um response do tipo API response com um general model output. E para esse caso, o status code retornado pela nossa API será 200 OK. Porém, para o caso em que nós recebermos um ID que não está cadastrado no banco de dados, nós retornaremos um problem details com o status code 404, informando que o ID não foi encontrado. Beleza. Com o ID em mãos, nós instanciamos o nosso input, aqui no caso é getInput para o vídeo, nós temos o getVideoInput, e enviamos esse input junto com o cancelationToken para o nosso useCase através do mediator, certo? E o useCase, ele nos retorna o output. Ele nos retorna, no caso aqui, o gênero relacionado ao ID que foi enviado aqui na requisição. Para o nosso caso, nós receberemos um videoModelOutput, Então basta nós retornarmos um OK com o nosso API Response e o Output que nós recebemos lá do Use Case, certo? Para o caso em que nós temos um erro, em que o ID não foi encontrado, o nosso repositório, como nós vimos, creio que na aula anterior, ele lança uma exceção, uma exceção do tipo Not Found Exception, e nós capturamos essa exceção. Nesse filtro global, filters API global exception filter. Então, quando a nossa sessão é do tipo not found exception, nós retornamos o problema de tails, informando aqui o type not found e o detalhe é a própria mensagem de erro que veio lá no nosso repositório. Nós informamos que o status é 404, beleza? É isso, pessoal. Para vídeo, nós teremos exatamente o mesmo comportamento.

**[02:52]** Porém, nós vamos instanciar um input diferente, né? Será o getVideoInput, e nós retornaremos também um output diferente. Porém, toda a lógica aqui restante é exatamente igual. Então, por que não copiarmos esse método aqui, levarmos lá para o videoOutput, para o videoController, videosController, desculpa pessoal, videosController, e adicionar aqui. Nós vamos adicionar aqui no final, e nós vamos simplesmente alterar o que nós precisamos alterar aqui. O return agora ele é um video model output. O status code permanece sendo 200 OK. No caso de erro nós também retornaremos um problem details. Nós não vamos mudar isso também com o status code 404. Nós precisamos receber um ID que é do tipo guide. Então nós temos uma restrição aqui. E beleza. Agora nós vamos enviar para o nosso use case usando o mediator um get video input.

**[03:53]** Dessa forma, o mediator sabe qual é o use case que ele precisa chamar. Esse input aqui está mapeado para o use case de busca de vídeo pelo ID de acordo com o input. O mediator faz essa interpretação, esse mapeamento entre o input e o seu respectivo use case, certo? E aqui nós também precisamos mudar o nosso API response para o tipo genérico vídeo model output. Pessoal, é isso. Simples assim. Vamos dar um build aqui no nosso projeto. Vamos verificar se nós não temos nenhum erro de compilação. Beleza. A compilação foi executada com sucesso. E agora que nós já temos os testes desenvolvidos, basta nós procurarmos aqui nosso GetVideo e executarmos os dois cenários de teste que nós temos. Uma busca de vídeo com sucesso e um erro 404 quando a ID não for encontrada. Vamos rodar os testes. Bom, precisamos garantir O nosso container está rodando aqui com MySQL, beleza? Está rodando. E que os nossos testes já passaram. O nosso endpoint está se comportando da maneira como nós esperávamos. Enquanto a busca de vídeo pelo IDE é isso, pessoal. Eu espero que vocês tenham gostado, espero que vocês tenham aprendido. Vejo vocês na próxima aula.

---

← [Teste do endpoint de busca de vídeo com Id não cadastrado](../m20-videos-api-interface-adapters/f336-m20-a19-teste-do-endpoint-de-busca-de-video-com-id-nao.md) · [Teste do endpoint de atualização de vídeo sem relacionamentos](../m20-videos-api-interface-adapters/f336-m20-a21-teste-do-endpoint-de-atualizacao-de-video-sem.md) →
