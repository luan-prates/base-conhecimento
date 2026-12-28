---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "REST e Níveis de Maturidade na prática"
modulo: "Exemplo de uso freestyle do REST"
aula: 4
titulo: "Uso anemico dos verbos HTTP"
duracao: "03:43"
status: transcrita
conteudo_id: 14742
video_id: "6bceac8d-6c0c-4519-bb94-4a3296ff93f4"
temas: []
---

# Uso anemico dos verbos HTTP

[Full Cycle 4.0](../../00-full-cycle-4.md) › [REST e Níveis de Maturidade na prática](../f406-rest-e-niveis-de-maturidade-na-pratica.md) › [Exemplo de uso freestyle do REST](f406-m03-exemplo-de-uso-freestyle-do-rest.md)

← [Design incorreto das URL](../m03-exemplo-de-uso-freestyle-do-rest/f406-m03-a03-design-incorreto-das-url.md) · [Mal uso de media types](../m03-exemplo-de-uso-freestyle-do-rest/f406-m03-a05-mal-uso-de-media-types.md) →

## Transcrição

**[00:00]** Tchau, beleza? Continuando essa saga aqui do nosso curso de REST, agora nós vamos analisar os verbos HTTPs. Então, vamos lá para a nossa listinha aqui novamente. Nós já vimos que só temos a utilização de dois verbos. E a questão não é o número de verbos que você está utilizando. A questão é que, dado as operações que nós temos em cima, eu já vou falando o nome de recursos, nós poderíamos ter uma variação desses verbos para que a gente tivesse aquela interface uniforme. Então, a gente está falando, nessas duas aulas, justamente daquele princípio da interface uniforme. Mas, pelo menos, nós temos um uso semântico desses verbos de uma forma mais assertiva, porque toda vez que eu quero fazer uma mudança no estado, lembra? Máquina de estados estou usando o post e na hora de pegar alguma coisa estou usando o verbo get, apesar que eu não sei exatamente se o get não muda algum estado importante dentro do sistema.

**[01:10]** E aí nós temos toda a disposição aqui no arquivo api.http demonstrando tudo o que está sendo feito. demonstrando tudo que está sendo feito. Então nós temos aqui, vamos colocar assim uma não riqueza, uma anemia do uso dos verbos. É aquela história, o verbo ele anda em conjunto com o recurso do REST. E como nós não estamos nos preocupando em trabalhar com recursos, aqui está mais um RPC, Remote Procedural Call, Remote Procedural Call é mais flexível junto com o HTTP, então acaba que os verbos também vão sendo usados somente o Post-Get.

**[01:58]** Lá no início da web, quando foi lançado a versão 1.0 do HTTP e tal, o web só tinha esses dois verbos, né? Depois foram se lançando outros verbos para que a gente pudesse ter uma linguagem mais sofisticada para mostrar exatamente a operação que está sendo feita ou dispor essas operações. Mas a gente também precisa, nesse cenário dessa API aqui, melhorar também essa questão desses verbos. Mas ainda bem que essa API não tem um caso, por exemplo, quando eu vou criar um Customer aqui, isso aqui não está sendo get, né?

**[02:46]** Isso aqui não está sendo get. Porque se isso aqui for get quando fosse enviado, como o get não tem bory ali, ele não vai aceitar o HTTP não aceita bory, eu teria que passar o nome e todas as outras informações via carry stringring aqui, né? Aí seria terrível. E ainda por cima se passaria o password aqui. Aí, independente do que você está fazendo, a URL é pública, esse password facilmente seria capturado, né? E acredite,istem APIs dessa forma E tem pessoas que não tem esse conhecimento E isso representa um risco Tremendo Deixa eu voltar aqui pra ficar como estava antes Aqui Show de bola Então pessoal, vamos seguir na nossa saga É isso aí e até a próxima

---

← [Design incorreto das URL](../m03-exemplo-de-uso-freestyle-do-rest/f406-m03-a03-design-incorreto-das-url.md) · [Mal uso de media types](../m03-exemplo-de-uso-freestyle-do-rest/f406-m03-a05-mal-uso-de-media-types.md) →
