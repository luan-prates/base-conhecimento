---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "REST e Níveis de Maturidade na prática"
modulo: "Level 3 - Hypermedia Controls"
aula: 3
titulo: "JSON Hal"
duracao: "04:11"
status: transcrita
conteudo_id: 14859
video_id: "8f560e90-f0f7-49eb-b3c5-7648e07d88a6"
temas: []
---

# JSON Hal

[Full Cycle 4.0](../../00-full-cycle-4.md) › [REST e Níveis de Maturidade na prática](../f406-rest-e-niveis-de-maturidade-na-pratica.md) › [Level 3 - Hypermedia Controls](f406-m07-level-3-hypermedia-controls.md)

← [Chegando a glória do REST](../m07-level-3-hypermedia-controls/f406-m07-a02-chegando-a-gloria-do-rest.md) · [Exemplo de API Level 3 com JSON Hal](../m07-level-3-hypermedia-controls/f406-m07-a04-exemplo-de-api-level-3-com-json-hal.md) →

## Transcrição

**[00:00]** Talvez, beleza? Continua nossa saga aqui no nosso curso de REST. Agora nós vamos falar sobre uma discussão que ela sempre vem à tona na comunidade web como um todo, para que a gente tenha um padrão de retorno de um JSON ou XML, principalmente, para um formato padronizado. É que a gente definiu aqui no nosso VS Code esse formato, a gente tem o data, posso ter ali o recurso com o mera, eu tenho o mera aqui. Mas ao longo do tempo ficou-se pensando assim, como que a gente teria um padrão aceitável, ou que todo mundo pudesse usar, que fosse bacana, que contemplasse toda a necessidade de retornar um JSON ou um XML contendo as HyperMidias.

**[00:48]** Foi aí que surgiu, em 2013, aqui pelo Mike Kelly, o HALJSON. Primeiramente, o HAL é um acrônimo para Hypertext Application Language, ou linguagem de aplicação de Hypermedia. E depois ele acabou criando aqui um formato para o JSON. Então, eu vou deixar esse link aqui como referência. E aí ele propõe que quando você vai retornar esse novo formato, para poder deixar bem claro que não é um JSON comum, você vai justamente retornar ali o HAL mais JSON, isso aqui está totalmente dentro do esperado, posso ter esse mais ali no media type, né, e aí o formato ficaria assim.

**[01:44]** os links com os relations, posso ter outras informações também. Já aqui eu tenho informações sobre o processamento que aconteceu, eu poderia colocar, ele colocou ali atualmente processado 14, ship today 20, e na parte do embedded, que é justamente o data que nós temos. E na parte do Embedded, que é justamente o Data que nós temos. Então, esse Embedded todo aqui engloba ali o Data, ele pode ter, como ele vai ser aqui um objeto, né, se eu quisesse retornar uma coleção de dados, eu colocaria uma chave para ela e colocaria ali minha coleção de dados. Eu posso, enfim, o Embedded aqui fica, como ele é um objeto, você pode retornar chave e valor o quanto você quiser. E aí ele explica aqui justamente as próprias questões do REST que a gente já viu aqui durante o curso.

**[02:33]** Enfim, aí ele vem aqui justificando porque que ele utiliza esse RAL, né? Mas a gente pode até pesquisar aqui, HowRFC, e aqui que está a grande questão. Tem o link aqui do GitHub em relação a essa RFC que foi proposta e tem aqui a documentação dela. ela ainda está em draft e a questão é justamente essa, porque isso não é um padrão para web que foi aceito por todo mundo. Então, o JSON, HAL, ainda está em draft, mas se você não quiser utilizar, não tem nada a ver com você não estar no nível 3.

**[03:26]** Você utiliza as hypermedias conforme você achar necessário desde que você esteja seguindo pelo menos aquela RFC lá do weblink, que tem lá o rel, o type e o href então ele não é um consenso, acho que a palavra correta seria essa, ele não é um consenso da comunidade, mas você vai encontrar muitas APIs que trabalham com esse conceito aqui. Mas eu acho que isso aqui é muito bom justamente porque às vezes quando você não tem um padrão você pode usar isso aqui. Na próxima aula eu vou mostrar uma API que usa isso aqui como exemplo e essa API também ela vai servir como referência para quando você quiser se inspirar nos padrões dela para poder melhorar ainda mais o seu REST. Então, pessoal, vamos seguir a nossa saga. É isso aí e até a próxima.

---

← [Chegando a glória do REST](../m07-level-3-hypermedia-controls/f406-m07-a02-chegando-a-gloria-do-rest.md) · [Exemplo de API Level 3 com JSON Hal](../m07-level-3-hypermedia-controls/f406-m07-a04-exemplo-de-api-level-3-com-json-hal.md) →
