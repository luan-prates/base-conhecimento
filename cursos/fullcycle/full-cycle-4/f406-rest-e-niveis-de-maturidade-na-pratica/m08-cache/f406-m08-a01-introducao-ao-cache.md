---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "REST e Níveis de Maturidade na prática"
modulo: "Cache"
aula: 1
titulo: "Introdução ao cache"
duracao: "03:18"
status: transcrita
conteudo_id: 14861
video_id: "40564554-e05d-4e7d-8290-a712bd69b160"
temas: []
---

# Introdução ao cache

[Full Cycle 4.0](../../00-full-cycle-4.md) › [REST e Níveis de Maturidade na prática](../f406-rest-e-niveis-de-maturidade-na-pratica.md) › [Cache](f406-m08-cache.md)

← [Exemplo de API Level 3 com JSON Hal](../m07-level-3-hypermedia-controls/f406-m07-a04-exemplo-de-api-level-3-com-json-hal.md) · [Razões para nao cachear ou tomar cuidado com o cache](../m08-cache/f406-m08-a02-razoes-para-nao-cachear-ou-tomar-cuidado-com-o.md) →

## Transcrição

**[00:00]** Salve, Deus, beleza? Nós já vimos no capítulo de conceitos do REST que o cache é um dos principais princípios do REST. Mas o que é cache? Podemos definir cache como a capacidade de armazenar cópias de dados acessados com frequência em vários lugares. No caso da web, no processo de requisição e resposta. Quando um cliente faz uma solicitação para o servidor, antes de o servidor processar aquela solicitação, ele verifica se tem uma cópia da resposta em cache. Se tiver, ele devolve a resposta do cache e se não tiver, processa a solicitação e devolve a resposta para o cliente. Mas podemos ter vários caches ao longo do caminho de requisição e resposta.

**[00:48]** O servidor de origem, como a nossa API Node.js, controla o cache. Ela pode definir se a resposta pode ser cacheada ou não. E por quanto tempo ela pode ser cacheada. Além disso, nós podemos definir o caching em um intermediário e se ele pode ser cacheado, inclusive, no próprio browser. Trabalhar com caching traz uma série de benefícios, como reduzir a largura de banda, por exemplo. Ao reduzir o número de saltos de rede para retornar a representação de dados, o cache reduz o uso da largura de banda. Imagine que você está assistindo um filme na Netflix. Esse vídeo pode estar no servidor do seu provedor de internet.

**[01:35]** Então você não precisará baixá-lo lá do servidor da Netflix. Quantos saltos de rede você economizou? Muitos, né? Ele também reduz o tempo de resposta. Como já teremos o cache armazenado, o tempo de resposta será muito mais rápido, porque não precisaremos processar a solicitação novamente. Ele também reduz a carga no servidor. Como já temos o cache armazenado, o servidor não precisará processar a solicitação novamente, o que reduz a carga do servidor, liberando recursos para atender outras solicitações. E também reduz falhas. O servidor de origem pode estar fora do ar, mas se tivermos o cache armazenado localmente ou em intermediários, o cliente ainda poderá acessar representação de dados. Nós já falamos aqui no curso que um outro princípio do REST é ser stateless, ou seja, o servidor não deve manter o estado da sessão do cliente entre as chamadas, entre as requisições.

**[02:39]** Isso faz com que o cliente deva enviar todas as informações necessárias para o servidor entender e responder a requisição, incluindo tokens ou outras informações de autenticação. Isso é claro, isso pode aumentar o consumo de dados na rede e o cache pode justamente ajudar a reduzir esse consumo. ajudar a reduzir esse consumo. Então, esse é o nosso primeiro panorama sobre cash. Eu queria falar para vocês sobre os benefícios e um pouquinho de como ele funciona na web. Nós vamos avançando aqui durante esse capítulo. É isso aí e até a próxima.

---

← [Exemplo de API Level 3 com JSON Hal](../m07-level-3-hypermedia-controls/f406-m07-a04-exemplo-de-api-level-3-com-json-hal.md) · [Razões para nao cachear ou tomar cuidado com o cache](../m08-cache/f406-m08-a02-razoes-para-nao-cachear-ou-tomar-cuidado-com-o.md) →
