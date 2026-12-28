---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos API - Interface Adapters"
aula: 15
titulo: "Implementação do endpoint de listagem de vídeos"
duracao: "05:30"
status: transcrita
conteudo_id: 11031
video_id: "f4dd56a3-fa8b-4ea2-b3de-0fae3cc1ddb4"
temas: []
---

# Implementação do endpoint de listagem de vídeos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos API - Interface Adapters](f336-m20-videos-api-interface-adapters.md)

← [Teste da pesquisa de vídeos no endpoint de listagem](../m20-videos-api-interface-adapters/f336-m20-a14-teste-da-pesquisa-de-videos-no-endpoint-de.md) · [Correção da inserção de registros de mídia no banco de dados Parte 1](../m20-videos-api-interface-adapters/f336-m20-a16-correcao-da-insercao-de-registros-de-midia-no.md) →

## Transcrição

**[00:00]** Olá pessoal, sejam muito bem-vindos a mais uma aula aqui do nosso curso. E na aula de hoje nós iremos criar de fato o nosso endpoint de listagem de vídeos lá no nosso vídeos controller. E esse endpoint, ele precisa receber como parâmetro a página que o usuário deseja receber, a quantidade de registros por página, o termo de busca, o campo que ele deseja utilizar como base para ordenação e a direção da ordenação. Em todos os demais controllers pessoal que nós trabalhamos até aqui, a parte de gênero, de cache members, de categorias, nós temos essas mesmas funcionalidades. Então nós podemos utilizar esses métodos que nós já implementamos para as outras entidades como base para a nossa listagem de vídeos. É por isso que nós vamos vir aqui até a nossa Solution Explorer. Eu vou utilizar aqui como referência o o controller de gêneros, o GenerousController, e nós iremos copiar esse trecho de código aqui referente ao método de listagem. Então, nós vamos copiar. Vamos vir até o nosso VideosController e vamos adicionar esse método no nosso VideosController. Porém, aqui nós precisamos alterar o ResponseType para ListVideosOutput. O status code continua sendo 200 OK.

**[01:17]** Nós estamos recebendo aqui todos os parâmetros, que eu já expliquei para vocês anteriormente. A página, quantidade de itens por página, o termo de busca, o campo para ordenação e a direção de ordenação. E o nosso input, ele precisa ser do tipo list, videos, input. E agora nós estamos fazendo a verificação. Se a página não é nula, então nós vamos fazer a atribuição, senão nós vamos manter o valor padrão. Per page, a mesma coisa e assim por diante. Também para o search e o search e o dir. E nós vamos só alterar esse string aqui em letra maiúscula para letra minúscula. É o padrão aqui, o Visual Studio inclusive recomenda que seja feita essa alteração. Então nós vamos colocar aqui string. Mas em termos de funcionalidade não vou alterar em nada, pessoal. É só mesmo uma preferência minha, pessoal. Bom, e aqui o nosso response também precisa ser alterado, certo? Nós precisamos aqui aplicar o tipo correto o Output, que no nosso caso é VideoModelOutput. Beleza, pessoal? Então, nós já temos aqui o nosso método implementado no nosso controller. É bem simples, não tem nenhum segredo. Nós vamos dar um build na nossa solution. Vamos verificar se tudo continua compilando, pelo menos. E sim, todos os projetos compilaram. Vamos abrir o nosso teste Explorer.

**[02:45]** E vamos executar todos os testes. Nós vamos executar inclusive os testes de integração e os testes unitários para verificar se tudo continua funcionando conforme nós esperávamos. Vamos aguardar. Os testes demoram um pouquinho. Bom, nós temos aqui a parte de categoria já funcionando corretamente. Vou pausar aqui, pessoal, a gravação do vídeo. E assim que finalizar a execução de todos os testes, nós voltamos. Bom pessoal, os testes acabaram de ser executados, e como vocês podem verificar aqui, temos algumas falhas. Temos aqui que 16 dos nossos testes falharam, porém, felizmente, todos eles são relacionados à parte de listagem de vídeos, que é onde nós estávamos trabalhando, então tudo que já estava funcionando antes, continua funcionando. Se nós olharmos aqui, nós temos que um dos nossos testes passou, que é a parte em que nós verificamos se o retorno do endpoint é uma lista vazia quando não temos nenhum vídeo cadastrado.

**[03:45]** Então, no caso de nós não termos salvado nenhum vídeo no banco de dados, o teste passou com sucesso. Por isso, se nós olharmos aqui para as mensagens de erro da execução do cenário de listagem de vídeos básico, sem verificação de paginação, de ordenação, enfim, o cenário básico aqui, nós temos um erro relacionado ao Entity Framework. Aqui nessa linha, nós temos que não foi possível adicionar ou atualizar uma linha filha, um registro filho. O que significa isso? O Entity Framework tentou adicionar no banco de dados, ou atualizar, um registro que possuía uma chave estrangeira apontando para uma outra tabela, porém, essa chave estrangeira estava apontando para um registro que não existia nessa tabela. E, no caso, nós estamos falhando aqui, nós estamos falando da tabela de mídia. A tabela de mídia ela está relacionada com a tabela de vídeos. Então, mídia tem uma chave estrangeira, tem uma foreign key apontando para a tabela de vídeos. E o que aconteceu aqui foi que o Entity tentou salvar um registro de mídia apontando para um ID de vídeo que não existia. E esse erro, pessoal, ele é um pouco mais complicado do que parece. Ele está relacionado ao nosso mapeamento, o mapeamento das entidades lá no Entity Framework, a forma como isso foi feito.

**[05:08]** a forma como os relacionamentos foram construídos. Nós vamos demorar um pouquinho para entender o problema e então corrigir. E é por isso que nós teremos uma aula exclusiva para corrigir esse problema. Nós faremos isso na próxima aula. Então vejo vocês na próxima aula, onde nós faremos com que todos esses testes sejam executados com sucesso. Até a próxima aula.

---

← [Teste da pesquisa de vídeos no endpoint de listagem](../m20-videos-api-interface-adapters/f336-m20-a14-teste-da-pesquisa-de-videos-no-endpoint-de.md) · [Correção da inserção de registros de mídia no banco de dados Parte 1](../m20-videos-api-interface-adapters/f336-m20-a16-correcao-da-insercao-de-registros-de-midia-no.md) →
