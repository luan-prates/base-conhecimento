---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Design Docs com IA"
modulo: "Diagramas - Design e Arquitetura"
aula: 10
titulo: "Flowchart e Sequence Diagram"
duracao: "04:32"
status: transcrita
conteudo_id: 17079
video_id: "d78ae63e-493e-4bd9-9960-1f61df7afaa1"
temas: []
---

# Flowchart e Sequence Diagram

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Design Docs com IA](../fc07-design-docs-com-ia.md) › [Diagramas - Design e Arquitetura](fc07-m05-diagramas-design-e-arquitetura.md)

← [Diagramas Mermaid](../m05-diagramas-design-e-arquitetura/fc07-m05-a09-diagramas-mermaid.md) · [Prática, Class e ER Diagram](../m05-diagramas-design-e-arquitetura/fc07-m05-a11-pratica-class-e-er-diagram.md) →

## Resumo da plataforma

### Flowchart: fluxo de decisão e caminhos alternativos
Flowchart em Mermaid representa um processo como uma sequência de passos conectados por decisões. Ele serve para responder perguntas do tipo “qual caminho o sistema segue quando uma condição muda?” e funciona especialmente bem quando há bifurcações explícitas. Em documentação técnica, isso torna visível a lógica operacional sem exigir leitura direta do código.

No Rate Limiter, o flowchart modela a decisão do `Storage Mode`. Retomando o cenário já conhecido do middleware e do storage adapter, a camada nova aqui é o caminho comportamental entre `Redis` e `Memory`: com `Redis`, o fluxo segue para script Lua, uso de `EvalSha` e estado compartilhado no Redis; com `Memory`, o fluxo segue para `mutex`, `LocalMap` e estado isolado no processo. O valor do diagrama está em mostrar que a mesma responsabilidade de persistência muda de implementação e de propriedade operacional conforme o modo escolhido.

### Redis versus Memory no fluxo
A ramificação `Redis` representa um caminho voltado a consistência distribuída. O script Lua concentra a operação no servidor Redis, e o uso de `EvalSha` preserva atomicidade ao executar a lógica como uma unidade única. Isso importa porque o estado do rate limiting deixa de ser local e passa a ser compartilhado entre instâncias.

A ramificação `Memory` representa um caminho local ao processo. O `mutex` protege concorrência dentro da instância, enquanto o `LocalMap` mantém o estado em memória sem compartilhamento externo. Essa alternativa simplifica a execução, mas o isolamento do estado muda o comportamento do sistema em cenários com múltiplas réplicas.

### Sequence Diagram: troca de mensagens ao longo do tempo
Sequence Diagram em Mermaid representa interações temporais entre participantes. Em vez de enfatizar decisões de caminho, ele mostra quem chama quem, em que ordem, e qual resposta retorna em cada etapa. Esse formato é adequado quando a pergunta principal é “como a requisição atravessa os componentes até produzir a resposta?”.

No exemplo do Rate Limiter, a sequência começa com o `client` enviando um `HTTP request` ao middleware já visto anteriormente como ponto de entrada. O middleware trabalha com o contexto da requisição, obtém a chave e delega a checagem ao `rate limiter`, que lê e altera o estado no storage antes de devolver a decisão. Essa leitura temporal deixa explícito onde a decisão nasce e em que ponto ela volta para o fluxo HTTP.

### Sequência da decisão allow/deny
Quando a decisão retorna como permitida, o processamento continua até o `handler`, que representa o controller responsável por executar a lógica de negócio e produzir a resposta HTTP. Nesse caminho, os headers associados ao rate limiting acompanham a resposta bem-sucedida. O diagrama deixa claro que a limitação ocorre antes da regra de negócio principal, não depois.

Quando a decisão retorna como negada, o fluxo não segue para o `handler`. O middleware adiciona o header `Retry-After` e encerra a requisição com `HTTP 429 Too Many Requests`. Essa bifurcação temporal complementa o flowchart: um mostra a lógica de escolha do storage, o outro mostra o efeito dessa lógica no ciclo de vida da requisição.

### Como ler os dois diagramas em conjunto
Os dois diagramas descrevem o mesmo sistema por perspectivas diferentes. O flowchart responde qual caminho interno é seguido conforme o `Storage Mode`; o sequence diagram responde como os componentes colaboram ao longo do tempo para produzir `allow` ou `deny`. Usados juntos, eles conectam decisão estrutural de execução com comportamento observável na interface HTTP.

## Transcrição

**[00:01]** Bom, pessoal, vamos lá então, tá? Então, estávamos falando, né? Estamos falando de diagramas Mermaid, e aqui a gente tem o nosso primeiro tipo de diagrama, tá? É chamado de flowchart, que no final das contas é um fluxograma. Então, somente pra deixar bem claro e resumido, o que que isso significa? Ele vai representar pra gente fluxos de decisão, etapas e caminhos alternativos, vai ser ideal para mostrar lógica de processos e pipelines, ele vai ser muito útil em documentação de sistemas, API e automações. Então, olha só que interessante, pessoal, eu tenho um fluxo aqui que é verificar a chave do cara para o nosso Rate Limiter. Então, eu vou verificar a chave, vou verificar qual Storage Mode que a gente tem aqui, e eu posso ter Redis ou posso ter Memory. Se for Redis, eu vou usar um script Lua, Se for Memory, eu vou trabalhar com o Mutex. Se for usar Script Lua, eu vou usar o EvalChar para fazer atomicidade. Se for Memory, eu vou trabalhar com LocalMap. Se for o Redis, ele vai ser com Redis State, ele vai armazenar o estado no Redis. E aqui vai ser dentro do processo. Aqui é compartilhado, e aqui isolado, e aqui a gente tem a decisão baseado no Storage Mode que a gente teve. Então, se você perceber, ele é bem simples de se ver, ele é bem tranquilo. Se você coloca o código dele, fica bem simples de você conseguir entender de forma geral. Então, esse é o nosso primeiro tipo de diagrama, de formato de diagrama que a gente tem.

**[01:40]** um outro diagrama, né, e aí eu já não sei se todo mundo gosta. Eu sempre gostei, de forma geral, e tinha uma época que a gente usava muito mais, e eu acho que pela complexidade, às vezes, de ficar montando esse diagrama, ou tendo que pegar softwares para fazer e trabalhar com ML e tudo mais, e muita gente tem medo de a gente querer voltar para aquela época onde tudo tinha que ter tudo, eu acho que agora as coisas ficam um pouco mais fáceis, tá? Então, a gente tem o Sequence Diagram, que é o diagrama de sequência. Então, o que ele faz? Na realidade, ele mostra a troca de mensagens entre os componentes ao longo do tempo. Ele é excelente para a gente visualizar chamadas entre os serviços, APIs, banco de dados, ajuda a gente a identificar as dependências e os gargalos de comunicação. Então, se você olhar aqui, galera, olha que interessante. Eu tenho um client que faz um HTTP request, né? Quando chega o HTTP request, ele vai bater no meu middler, Esse meu middler vai verificar, vai ter um contexto, que é porque a gente está falando de goal, e depois eu tenho a chave. Baseado nisso, ele vai mandar pra gente pro rate limiter, o rate limiter vai ler e vai alterar o estado do nosso storage e vai retornar o estado que aquilo está naquele momento. E aí ele vai decidir se ele deve, no final das contas, negar ou não. Então, a decision volta pra cá.

**[03:05]** Entendeu? E aqui é o interessante, ó. Se for true, vai cair a decisão e vai pra cá. Agora eu tenho outro aspecto aqui, né? Se essa decisão for ok, o que vai acontecer? Simplesmente vai continuar o nosso processamento e a gente vai ter o response HTTP com os headers que acaba acontecendo. Dependendo da decisão, se for falso, o que vai acontecer? Ele vai dar um add retry after e vai retornar ali pro request HTTP 1429 falando que é too many requests. Então, perceba que, olha que interessante, eu tenho duas alternativas que podem acontecer aqui para mim. Adicionar o headers, caso de true, e caso ao contrário, ele retorna o 429. Então, esse aqui é um diagrama de sequência bem legal. E o que é esse handler aqui, Wesley? Aqui, provavelmente, é o controller que acaba sendo chamado quando ele recebe a chamada HTTP. Ele vai executar um handler, que é um controller, no final das contas, para retornar e executar as nossas regras de negócio, chamar os bancos de dados ao pontapé inicial. Mas o interessante é que a gente tem toda essa parte do middleware, do rate limiter, do storage, para fazer todas essas verificações. Beleza? Então, isso aqui é um diagrama de sequência aqui no final dos pontos. Para esse vídeo não ficar grande, no próximo vídeo a gente vai falar de outros diagramas também.

---

← [Diagramas Mermaid](../m05-diagramas-design-e-arquitetura/fc07-m05-a09-diagramas-mermaid.md) · [Prática, Class e ER Diagram](../m05-diagramas-design-e-arquitetura/fc07-m05-a11-pratica-class-e-er-diagram.md) →
