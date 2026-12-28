---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Gateway de Vídeo"
aula: 4
titulo: "Implementação do SaveVideo"
duracao: "05:04"
status: transcrita
conteudo_id: 12734
video_id: "77725d45-81f4-43f3-84c6-329572e38701"
temas: []
---

# Implementação do SaveVideo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Gateway de Vídeo](f337-m19-gateway-de-video.md)

← [Testes de Integração do SaveVideo](../m19-gateway-de-video/f337-m19-a03-testes-de-integracao-do-savevideo.md) · [Testes de Integração do DeleteVideo](../m19-gateway-de-video/f337-m19-a05-testes-de-integracao-do-deletevideo.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso. Nesta aula nós iremos criar a implementação do método SaveAsync lá no repositório de vídeo. Então vamos lá, nós vamos abrir aqui a pasta Source, vamos abrir o projeto de infraestrutura, a partir data.es, elasticsearch, vamos até Repositories e aqui nós vamos primeiro criar o repositório, nós não havíamos criado ainda a classe, então nós vamos criar aqui vídeo, repository, beleza, e nós vamos aqui, claro, implementar iVideoRepository, vamos implementar aqui todos os métodos de forma padrão, lançando uma exceção non-implemented exception, e agora nós teremos aqui uma referência ao Elastic Client, então nós teremos um private-read-only iElasticClient, vamos importar aqui os usings, nós precisamos importar este using do Elastic Client e precisamos também inicializar este campo através do construtor. Bom, já temos o Elastic Client em mãos, agora fica simples, né, nós vamos primeiro transformar essa entidade de vídeo que nós estamos recebendo aqui no método SaveAsync em um VideoModel, que é aquela classe que nós criamos de acordo com a modelagem de banco de dados, que não corresponde necessariamente à nossa modelagem de domínio. Então nós teremos o seguinte, nós vamos aqui ter o nosso model, que será definido a partir de VideoModel.FromEntity, que é o método que nós ainda iremos criar. Então, inclusive, já vamos criar, vamos interromper aqui o desenvolvimento do método por enquanto, para nós criarmos este FromEntity aqui dentro. E é um método simples, é um método de mapeamento, nós vamos se tornar aqui um VideoModel, beleza, e nós teremos aqui um simples mapeamento, por isso eu vou só copiar e colar, porque não tem muito segredo, né, ao invés de

**[01:43]** Entity aqui, eu vou colocar Video, para nós mantermos aqui o nome mais adequado. E bom, eu acho que o que vale a pena nós saltarmos aqui as URLs novamente, elas vêm do value object medias, e nós temos também os relacionamentos onde nós fazemos uma projeção para se adaptar aqui ao modelo de banco de dados, né, para categoria e gênero nós utilizamos somente o ID e o nome, para CastMembers nós utilizamos o ID, o nome e o type. Beleza, então nós já temos aqui o nosso VideoModel, se nós voltarmos nós já não temos mais erro na chamada do método fromEntity, e agora que nós temos o Model, vamos aqui utilizar o await, para isso nós precisamos transformar esse método no método assíncrono, nós colocamos aqui a annotation async, ou melhor dizendo a keyword async, e agora nós vamos chamar client e index document async, conforme nós temos aqui o próprio GitHub Copilot sugerindo. Além disso, vamos repassar aqui o cancellation token, nós recebemos esse cancellation token, nós podemos repassá-lo aqui. E o método saveAsync, assim como nós fizemos para as outras entidades, é bastante simples, não tem nenhum segredo, simplesmente a indexação de um documento. Lembrando que nós não precisamos diferenciar update de criação, porque o próprio Elastic Client, o próprio Elasticsearch, na verdade, ele identifica qual é aqui, e se aquele documento já existe, ele simplesmente sobrescreve. Beleza, então nós já temos o método aqui implementado, nós vamos fazer a injeção de dependências, então vamos até aqui, service registration extensions, onde nós teremos o nosso iVideoRepository, que está mapeado para VideoRepository.

**[03:29]** Vamos também colocar o mapeamento, o default mapping aqui, para o nosso videoModel, assim como nós fizemos também para os outros models. Então, o mapeamento para videoModel, ele vai corresponder aqui ao índice de nome vídeo, que foi a constante que nós já criamos, e novamente, a propriedade que representa o ID do documento, é a propriedade ID. Beleza, eu acho que nós não precisamos adicionar mais nada aqui por enquanto. Agora vamos navegar até os nossos testes, nós podemos verificar que não há mais nenhum erro, nós não temos mais nenhuma mensagem de erro aqui nos projetos de teste. Nós podemos, aqui em integration tests, acessar vídeo, acessar save video test, e executar os testes. Lembrando que o Docker precisa estar rodando aqui com os nossos containers. Beleza, na verdade eu coloquei os containers errados para rodar, então deixa eu colocar aqui novamente, deixa eu abrir aqui, nós temos o nosso FC CodeFlix, catalogo testes, então deixa eu interromper aqui esses containers que estão rodando, vou executar os containers corretos, beleza, talvez demore um pouquinho aqui para nós identificarmos, ou para o container ser inicializado, mas nós vamos colocar para rodar aqui de novo, verificar se agora nós temos a execução com sucesso, e beleza, nós temos agora o nosso save video quando o input é válido, sendo salvo com sucesso, sendo persistido com sucesso, beleza?

**[04:54]** Então nós finalizamos assim a parte do save video, e na próxima aula nós começaremos a trabalhar com o delete video. Espero que você esteja gostando, vejo você na nossa próxima aula!

---

← [Testes de Integração do SaveVideo](../m19-gateway-de-video/f337-m19-a03-testes-de-integracao-do-savevideo.md) · [Testes de Integração do DeleteVideo](../m19-gateway-de-video/f337-m19-a05-testes-de-integracao-do-deletevideo.md) →
