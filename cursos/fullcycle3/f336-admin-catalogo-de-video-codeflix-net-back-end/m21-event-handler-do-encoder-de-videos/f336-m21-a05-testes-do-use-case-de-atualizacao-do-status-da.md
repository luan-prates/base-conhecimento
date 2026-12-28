---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Event Handler do Encoder de Vídeos"
aula: 5
titulo: "Testes do use case de atualização do status da Mídia - Parte 2"
duracao: "05:56"
status: transcrita
conteudo_id: 11192
video_id: "3f5290be-d8c9-4718-b1b5-afe5e6ad3a67"
temas: []
---

# Testes do use case de atualização do status da Mídia - Parte 2

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Event Handler do Encoder de Vídeos](f336-m21-event-handler-do-encoder-de-videos.md)

← [Testes do use case de atualização do status da Mídia - Parte 1](../m21-event-handler-do-encoder-de-videos/f336-m21-a04-testes-do-use-case-de-atualizacao-do-status-da.md) · [Testes do use case de atualização do status da Mídia - Parte 3](../m21-event-handler-do-encoder-de-videos/f336-m21-a06-testes-do-use-case-de-atualizacao-do-status-da.md) →

## Transcrição

**[00:00]** Olá pessoal, sejam muito bem-vindos a mais uma aula aqui do nosso curso. Na aula de hoje nós continuaremos a trabalhar com o cenário de teste do Use Case Update Media Status, assim como nós fizemos na aula anterior, onde nós validamos o comportamento do nosso Use Case para o caso em que o serviço de encoder realize o processamento de encoding com sucesso e nos notifique que de fato o arquivo foi processado e nos envie também o path onde o arquivo foi salvo lá no GCP. Bom, ficou só uma pendência que eu gostaria de corrigir. No final da aula eu disse para vocês que nós precisávamos verificar que o Unit of Work havia sido chamado a partir do método commit, então nós precisamos comitar as alterações de status da mídia no nosso repositório, porém ao invés de colocar Verify eu coloquei Setup, basta nós colocarmos Verify aqui no lugar de Setup e nós já não temos mais um erro de compilação aqui.

**[00:56]** Nós temos também um warning aqui no nosso Use Case, dizendo que temos algumas propriedades read-only que não foram instanciadas, o que faz sentido, nós esquecemos de instanciar, então nós vamos instanciar o nosso Read Repository, que é o Mock, beleza? Nós precisamos instanciar também o nosso Unit of Work e nós precisamos instanciar o nosso Use Case, será um Use Case.updateMediaStatus e nós passaremos para esse Use Case como primeiro parâmetro a instância do nosso repositório, nós vamos passar como segundo parâmetro a instância do Unit of Work e nós teremos aqui também um terceiro parâmetro, que será simplesmente um Logger, nós vamos importar aqui o Logger, nós precisamos importar o Logger do Microsoft Extensions Logging, então eu vou definir aqui, ilogger passando Use Case updateMediaStatus Bom, parece que o Visual Studio importou aqui a namespace incorreta, vamos verificar se nós conseguimos encontrar essa namespace Ele está pedindo para nós instalarmos o Package Microsoft Extensions Log Abstractions, então vamos instalar Beleza, já não temos mais um erro de compilação aqui E bom pessoal, para nós testarmos o cenário de erro no encoding, nós podemos utilizar como base esse mesmo caso de teste que nós criamos na aula anterior porque vai ser bastante semelhante, então nós vamos aqui copiar e colar esse mesmo caso de teste, nós iremos renomear esse método para HandleWhenFailed

**[02:44]** Precisamos atualizar também o DisplayName, o Trait nós vamos deixar da mesma forma, nós precisamos de um vídeo válido, nós precisamos de um input válido porém um input agora para o caso de erro, então nós vamos navegar até a nossa fixture, vamos duplicar esse método GetSucceededInCodeInput agora esse método se chamará GetFailedInCodeInput, onde nós receberemos o vídeo ID, nós teremos aqui o status da mídia sendo Error e ao invés de EncodedPath nós teremos um ErrorMessage, e a mensagem nós vamos definir aqui mesmo, que será There was an error while trying to encode video, então houve um erro enquanto tentávamos fazer o encode do vídeo, certo?

**[03:34]** nós já temos aqui esse método que nós podemos referenciar e utilizar no nosso caso de teste, então ao invés de GetSucceeded, GetFailedInCodeInput o nosso repositório precisa retornar o exemplo vídeo, quando nós chamarmos o método Get passando o ID do vídeo de exemplo que nós geramos então esse mock aqui está correto, nós teremos um VideoModelOutput sendo retornado pelo EasyCase também da mesma forma, então nós não vamos mudar nada aqui as verificações do Output continuam exatamente da mesma forma, nós vamos retornar todas as propriedades do vídeo de acordo com o VideoModelOutput porém agora nós temos um status diferente, o status da mídia pessoal neste momento será Error e o nosso EncodedPath será Nulo, nós não estamos salvando a mensagem de erro no nosso domínio, nós não temos uma coluna específica para isso no nosso banco de dados nós podemos deixar isso como responsabilidade da parte de observabilidade, então nós iremos ao invés de salvar o status de erro no banco de dados nós iremos fazer um log dessa mensagem de erro e nós podemos utilizar ferramentas de monitoramento, de observabilidade para monitorar os casos de erro e identificar os problemas que aconteceu durante o nosso consumo de eventos do serviço de encoder, beleza?

**[04:59]** então nós não vamos salvar, nós não precisamos verificar essa propriedade, inclusive é por isso que nós definimos aqui um Mock de um Logger no nosso EasyCase, nós utilizaremos essa instância de Logger para logar a mensagem de erro bom pessoal, quanto a esse cenário era isso que nós precisávamos testar, nós precisamos verificar também se o VideoRepository está sendo chamado de acordo com o que nós definimos aqui no Setup, nós vamos verificar também se o método Update é chamado e esse Update ele deve ser chamado passando a instância de ExampleVideo exatamente uma vez e da mesma forma o UnitOfWork também precisa comitar a transação, certo? nós trabalharemos em um terceiro cenário de teste na próxima aula, um cenário em que o status da mídia ele não é nem Completed e nem Error então é um status inválido e nesse caso o nosso EasyCase precisa lançar uma exceção faremos isso na próxima aula, vejo vocês lá

---

← [Testes do use case de atualização do status da Mídia - Parte 1](../m21-event-handler-do-encoder-de-videos/f336-m21-a04-testes-do-use-case-de-atualizacao-do-status-da.md) · [Testes do use case de atualização do status da Mídia - Parte 3](../m21-event-handler-do-encoder-de-videos/f336-m21-a06-testes-do-use-case-de-atualizacao-do-status-da.md) →
