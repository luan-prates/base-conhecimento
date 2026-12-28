---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "REST e Níveis de Maturidade na prática"
modulo: "Exemplo de uso freestyle do REST"
aula: 5
titulo: "Mal uso de media types"
duracao: "03:50"
status: transcrita
conteudo_id: 14743
video_id: "fb83791b-e79a-403f-b363-a27352b53628"
temas: []
---

# Mal uso de media types

[Full Cycle 4.0](../../00-full-cycle-4.md) › [REST e Níveis de Maturidade na prática](../f406-rest-e-niveis-de-maturidade-na-pratica.md) › [Exemplo de uso freestyle do REST](f406-m03-exemplo-de-uso-freestyle-do-rest.md)

← [Uso anemico dos verbos HTTP](../m03-exemplo-de-uso-freestyle-do-rest/f406-m03-a04-uso-anemico-dos-verbos-http.md) · [Uso pobre dos status code](../m03-exemplo-de-uso-freestyle-do-rest/f406-m03-a06-uso-pobre-dos-status-code.md) →

## Transcrição

**[00:00]** Salve, 10, beleza? Continua a nossa saga aqui no nosso curso de REST. Agora nós vamos falar sobre Media Types. Essa nossa API Freestyle, ela faz um uso muito pobre dos Media Types. Na verdade, o uso que ela faz é por conta do próprio framework que já está acrescentando algumas coisas ali, mas ela não tem devidos cuidados, porque uma vez que eu esteja trabalhando com uma API REST, porque uma vez que eu esteja trabalhando com uma API REST, JSON é uma opção de conteúdo que eu posso mandar e que eu posso receber. Mas eu posso trabalhar com qualquer outro formato. Na hora que eu estou fazendo aqui o envio dos dados para o login, e se eu quiser trabalhar com o Application Form URL Encoded, que é o que acontece quando você tem ali um formulário comum do HTML.

**[00:52]** Poderia receber o formato desse tipo aqui. Será que eu consigo lidar com ele? Ó, se eu coloco o application form URL encoded e estou enviando um JSON, isso aqui está totalmente errado. A resposta da API seria que não é possível trabalhar com esse formato, eu não aceito, não tem problema nenhum trabalhar somente com JSON. Se eu colocar um XML também, vai acontecer o mesmíssimo erro. Apesar que aqui na resposta, por causa do próprio Express, ele está retornando aqui um JSON, porque a gente acaba colocando lá no app.http essa parte aqui nos middles, que ele trabalha sempre com os middles, um express JSON. Mas eu não tenho aqui nenhuma validação de conteúdo e isso pode representar risco de segurança.

**[01:39]** Se eu até enviar um JSON inválido aqui, ele vai dar erro? Deveria dar erro, né? Olha só, nem está dando erro. Vou enviar somente um JSON. Se eu colocar algo assim. Aí ele já vai falar que eu estou enviando aqui um JSON inválido, ele vai validar ali, beleza. Isso aqui está dentro do esperado, até o status code também está correto, mas tem um caso bem emblemático, que é o caso dos... deixa eu fazer o login de novo aqui, é o caso do CSV do produto. Estou colocando aqui .csv.

**[02:29]** E aí eu consulto. Olha só o que está sendo retornado. O content type é o conteúdo que está no borrowing. Qual o tipo de conteúdo? Text HTML. Se você estivesse fazendo uma implementação disso, quando o browser fosse abrir esse documento, ele iria tentar interpretá-lo como um HTML. Também na hora do usuário salvar isso aqui, também poderia salvar num formato totalmente diferente. Então, o Media Type é essencial. É a linguagem, é o idioma que nós estamos falando. Você tem que ter isso muito claro. Se você tem uma API REST, você tem que trabalhar bem com esses media types. Validar, saber pedir também outros formatos.

**[03:16]** Por exemplo, eu chego aqui para a minha API e falo que eu quero o conteúdo, na verdade, em XML. E ela não vai me dar XML porque isso aqui é totalmente ignorado. Mas se eu estivesse mandando isso aqui, a minha API deveria retornar um erro, dizer que não é possível trabalhar com esse formato. Então, é a linguagem. Nós temos aqui uma linguagem muito pobre e nós temos que consertar isso também. Maravilha, pessoal. Então vamos seguir a nossa saga. É isso aí. E até a próxima.

---

← [Uso anemico dos verbos HTTP](../m03-exemplo-de-uso-freestyle-do-rest/f406-m03-a04-uso-anemico-dos-verbos-http.md) · [Uso pobre dos status code](../m03-exemplo-de-uso-freestyle-do-rest/f406-m03-a06-uso-pobre-dos-status-code.md) →
