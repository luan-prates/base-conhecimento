---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Event Handler do Encoder de Vídeos"
aula: 3
titulo: "Atualização do status da mídia em caso de erro - Camada de Domínio"
duracao: "03:16"
status: transcrita
conteudo_id: 11190
video_id: "3afe90a7-3d37-4ed8-bd97-6d4c1b648bfc"
temas: []
---

# Atualização do status da mídia em caso de erro - Camada de Domínio

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Event Handler do Encoder de Vídeos](f336-m21-event-handler-do-encoder-de-videos.md)

← [Testes unitários da atualização do status da mídia em caso de erro](../m21-event-handler-do-encoder-de-videos/f336-m21-a02-testes-unitarios-da-atualizacao-do-status-da.md) · [Testes do use case de atualização do status da Mídia - Parte 1](../m21-event-handler-do-encoder-de-videos/f336-m21-a04-testes-do-use-case-de-atualizacao-do-status-da.md) →

## Transcrição

**[00:00]** Olá pessoal, sejam muito bem-vindos a mais uma aula aqui do nosso curso, e na aula de hoje nós implementaremos os métodos que nós testamos na aula anterior, os métodos lá na classe mídia e na classe vídeo. Nós iremos primeiro trabalhar na classe mídia, então eu vou aqui copiar o nome do método que nós definimos o teste, no arquivo mídia teste, e nós iremos então, eu acho que nós conseguimos até utilizar o atalho aqui do Visual Studio, aqui nós temos a opção generate method, update as encoding error, vamos clicar aqui, e agora nós vamos navegar até este método, então nós já temos aqui o método implementado na classe mídia, e nós temos esse método lançando uma exceção que não é o que nós queremos, então nós vamos aqui simplesmente atualizar o status para mídiastatus.error, e nós iremos atualizar o encodedPath para nulo.

**[00:50]** É isso pessoal, na classe mídia era simplesmente isso que nós tínhamos que fazer, então nós vamos inclusive testar, porém nós não vamos conseguir compilar porque nós temos aqui na verdade um teste na classe vídeo teste, e está com erro de compilação, então nós precisamos definir aqui este método também na classe de vídeo, nós iremos gerar esse método, agora nós vamos navegar até o método gerado, e nós, eu vou até copiar aqui pessoal, esse método, perto do updateAsEncoded, nós teremos aqui o updateAsEncodingError, eu vou copiar a implementação no método updateAsEncoded, é bastante semelhante, e aqui ao invés de nós chamarmos updateAsEncoded, nós vamos chamar updateAsEncodingError, e não temos aqui nenhum arquivo para ser passado como parâmetro.

**[01:48]** E é isso pessoal, bem simples, então nós vamos agora compilar a nossa aplicação, opa, deixa eu voltar aqui na Solution Explorer, vamos compilar toda a aplicação, dar um rebuild, vamos verificar se há algum erro de compilação, não há, todos os testes compilaram com sucesso, e agora nós vamos aqui navegar até os nossos testes unitários, e vamos ver se nós encontramos os testes para entidade de vídeo, deixa eu abrir aqui o TestExplorer, para ficar mais fácil nós visualizarmos, nós vamos ter aqui os useCase, os testes dos useCases, temos aqui VideoAggregate, beleza, nós temos aqui a classe VideoTeste, nós temos os dois casos de teste aqui que nós criamos, nós vamos executar, ambos foram bem sucedidos, agora nós vamos navegar também até a parte de mídia, vamos dar uma olhada aqui, temos Domain, Mídia, Entity, temos quatro casos de teste, sendo que um deles foi o que nós criamos na aula anterior, vamos executar updateAsEncodingError, e perfeito, temos aqui todos os três testes que nós criamos, sendo executados com sucesso, vamos agora executar todos os testes unitários para verificar se tudo continua funcionando, e perfeito, não temos nenhum teste falhando.

**[03:10]** E é isso pessoal, essa aula foi bem simples, foi bem rápida, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes unitários da atualização do status da mídia em caso de erro](../m21-event-handler-do-encoder-de-videos/f336-m21-a02-testes-unitarios-da-atualizacao-do-status-da.md) · [Testes do use case de atualização do status da Mídia - Parte 1](../m21-event-handler-do-encoder-de-videos/f336-m21-a04-testes-do-use-case-de-atualizacao-do-status-da.md) →
