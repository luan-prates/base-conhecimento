---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos API - Interface Adapters"
aula: 19
titulo: "Teste do endpoint de busca de vídeo com Id não cadastrado"
duracao: "05:52"
status: transcrita
conteudo_id: 11035
video_id: "e16aa8cd-dff7-4275-a1b2-00ea9881cb34"
temas: []
---

# Teste do endpoint de busca de vídeo com Id não cadastrado

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos API - Interface Adapters](f336-m20-videos-api-interface-adapters.md)

← [Teste do endpoint de busca de vídeo pelo Id](../m20-videos-api-interface-adapters/f336-m20-a18-teste-do-endpoint-de-busca-de-video-pelo-id.md) · [Implementação do endpoint de busca de vídeo pelo Id](../m20-videos-api-interface-adapters/f336-m20-a20-implementacao-do-endpoint-de-busca-de-video-pelo.md) →

## Transcrição

**[00:00]** Olá pessoal, sejam muito bem-vindos a mais uma aula. E nós iremos continuar nessa aula com os testes end-to-end para o endpoint de busca de vídeo pelo ID. É por isso que nós continuaremos trabalhando na classe CatVideo API Test. E o nosso teste será referente a quando o usuário envia um ID de um vídeo que não existe no nosso banco de dados. Então nesse caso nós esperamos que a nossa API, que o nosso endpoint, retorne um 404 e uma mensagem de erro, beleza? Então vamos lá. Nós iremos Vamos chamar esse método, que é um método assíncrono e que retorna uma task de error 404 when id not found. Então, erro 404 quando id não for encontrado. Beleza, nós vamos copiar aqui nesse momento o fact e o trait, que nós geramos para o getVideo, para o caso de sucesso.

**[00:58]** Nós vamos só mudar o display name, né, para o nome do teste. É isso. E aqui, pessoal, nós também precisamos de... Precisamos ou não precisamos, na verdade? Isso vai depender de cada um, do gosto pessoal de cada um. Mas nós podemos ter uma lista de vídeos já cadastrados no banco de dados, então nós passamos um ID aleatório qualquer que não esteja dentro dessa lista, ou então nós não precisamos inserir nada no banco de dados, então simplesmente chamar a nossa API com qualquer ID, e então essa API tem que retornar 404. Porém, para nós termos um teste mais completo, um teste mais próximo dos cenários reais, eu gostaria de inserir no banco de dados uma lista de vídeos válido. Uma lista de vídeos válida, né? A lista é válida. Então vamos lá, criamos o exemplo vídeos. Nós não precisamos trabalhar com relacionamentos aqui, não faz sentido. Então, nós iremos em seguida inserir essa lista de vídeos válida no nosso banco de dados.

**[01:53]** Perfeito. E agora nós iremos gerar um ID aleatório. Então vamos chamar aqui de vídeo... ExampleVideoID. Nós iremos simplesmente dar um Guide.newGuide. E é isso. Nós vamos chamar aqui o nosso API Client da mesma forma como nós chamamos no caso de teste de sucesso. E aqui nós iremos colocar ExampleVideoID. Beleza, nós já temos o nosso response, o nosso output. Nós vamos testar aqui se o nosso response não é nulo. E também precisamos verificar o status code. Bem que no caso, o status code que nós esperamos é o not found. Not found. Perfeito. E agora nós vamos verificar se o nosso output também é diferente de nulo. Que nós esperamos uma mensagem de erro aqui no nosso output. E aqui nós precisamos só mudar o seguinte pessoal.

**[02:53]** Para o caso de sucesso, nós esperamos um teste API response com um videoModelOutput. Porém, para o caso de erro, nós esperamos um ProblemDetails. Diz que nós vamos adicionar aqui o ProblemDetails como o tipo genérico do método GET. Beleza. E aí nós vamos chamar o output.type, que é um dos campos aí do ProblemDetails. E esse type, ele deve ser notFound, que é o padrão para os casos de todos os testes que nós já fizemos até aqui. Então, se nós olharmos lá no nosso UseCase, vamos só garantir que é isso mesmo. Vamos abrir aqui o nosso GetVideo. Nós vamos até a implementação do nosso repositório. Vamos aqui verificar o método Get do VideoRepository. E aqui, quando nós temos que o nosso repositório retornou um vídeo nulo, se eu não registro nulo, ou seja, porque não existe no banco de dados, nós temos uma exceção sendo lançada. Vamos dar uma olhada, throw if null, onde nós lançamos um not found exception. Beleza, nós lançamos um not found exception com uma mensagem de erro, que é a mensagem vídeo, e o ID que nós passamos, not found. Porém, se nós olharmos aqui no nosso, na nossa camada de API, nós temos os filters, nós temos o API global exception filter. E quando a nossa exceção era do tipo not found exception, nós temos que o type é not found e o detail é a mensagem que foi passada a partir do nosso repositório, a partir do nosso use case, seja lá qual camada que lançou essa exceção. Beleza? Então vamos lá, vamos voltar aqui no nosso cenário de teste.

**[04:44]** Vamos dizer que esse output, com certeza, não é nulo nesse ponto aqui da verificação. Agora nós vamos chamar o output.detail e nós esperamos que esse output.detail ele seja. Vamos copiar a mesma mensagem de erro que nós temos aqui no nosso repositório, exatamente da mesma forma, e vamos colar aqui. Porém, esse id, ele precisa ser o example video id. E é isso, pessoal. Quando nós passarmos o ID inválido, o que nós esperamos que a nossa API retorne é um 404 com um tipo de mensagem de erro not found e a mensagem vídeo, seu respectivo ID not found. Beleza? Bom, esse endpoint de obtenção de vídeo pelo ID é bastante simples. Nós não temos muitos cenários para nós testarmos. Nós temos um ID. Se o ID existe no banco de dados, nós retornamos a entidade a qual se refere esse ID.

**[05:42]** Se não existe, nós retornamos no 404. Na próxima aula, pessoal, nós já vamos trabalhar de fato na implementação do endpoint. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Teste do endpoint de busca de vídeo pelo Id](../m20-videos-api-interface-adapters/f336-m20-a18-teste-do-endpoint-de-busca-de-video-pelo-id.md) · [Implementação do endpoint de busca de vídeo pelo Id](../m20-videos-api-interface-adapters/f336-m20-a20-implementacao-do-endpoint-de-busca-de-video-pelo.md) →
