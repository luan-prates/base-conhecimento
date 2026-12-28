---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "REST e Níveis de Maturidade na prática"
modulo: "Level 2 - HTTP Verbs"
aula: 10
titulo: "Status code 200"
duracao: "10:05"
status: transcrita
conteudo_id: 14802
video_id: "3ab6d5a3-0cd7-4fd3-8bf1-b6fbec3c4056"
temas: []
---

# Status code 200

[Full Cycle 4.0](../../00-full-cycle-4.md) › [REST e Níveis de Maturidade na prática](../f406-rest-e-niveis-de-maturidade-na-pratica.md) › [Level 2 - HTTP Verbs](f406-m06-level-2-http-verbs.md)

← [Introdução aos status codes](../m06-level-2-http-verbs/f406-m06-a09-introducao-aos-status-codes.md) · [Status code 400](../m06-level-2-http-verbs/f406-m06-a11-status-code-400.md) →

## Transcrição

**[00:00]** Salve, Deus, beleza? Continuando a nossa saga aqui no nosso curso de REST, agora vamos trabalhar com os status codes que representam um sucesso de uma chamada que aconteceu. Então o servidor vai falar ali, ok, então nós temos aqueles status codes da casa de 200, mas nós temos vários, né? Isso que eu quero mostrar pra vocês que, se você não conhece, existe, tem muito mais do que somente o 200. Existe 201, 202, 203, 204, 205, existe até 226. Cada um desses status codes aqui representa uma situação que foi atendida, mas tem o seu devido contexto. Então, quando você tiver uma situação que foi atendida, que ela for mais específica, procure ver os status codes.

**[00:49]** Eu não vou informar, não vou trabalhar com todos os status codes aqui no meio da nossa API, mas nós vamos usar os mais primordiais. A gente sabe que o 200 é o sucesso, você acessou uma página, teve qualquer coisa que aconteceu ali, normalmente ele vai te retornar um 200. Mas quando a gente está trabalhando com uma API REST, aí o cenário muda um pouco. Porque, vamos imaginar uma situação, a gente até já conversou sobre isso, vamos supor que a gente tenha a possibilidade de usar aqui um put ou um post num barra XPTO em que eu possa passar aqui o ID qualquer.

**[01:36]** Então, eu poderia ter uma situação que eu vou disponibilizar esse endpoint e às vezes esse ID pode existir. que eu vou disponibilizar esse endpoint e às vezes esse ID pode existir, então o que eu passar no corpo da minha request vai acabar atualizando se não existir, ele criou. Como que a gente vai representar essas duas situações diferentes? Tá, a gente poderia até colocar os dados aqui no data, como a gente já tem, né? E aqui numera, eu coloco um created, falso ou true, sei lá, alguma coisa assim. Agora fica até um pouco melhor. Mas a gente consegue representar isso com status code. Eu posso usar o status code 201 que é o created que é justamente para representar que existe um novo recurso no mundo ele foi criado então esse status code aqui representa muito melhor a operação de criar um recurso e a gente deixa o 200 para as outras situações então a gente vai fazer isso aqui.

**[02:49]** Antes desse next ser retornado, obviamente, eu vou colocar res status code 201. Pronto. Então, agora, quando eu criar o meu produto, ele está aqui como created isso muda totalmente a jogada, isso faz com que quem está consumindo saiba quando um recurso foi criado ou somente a sua solicitação foi atendida e tudo bem, como é o caso de um patch, eu faço o patch aqui, eu posso retornar um 200, sem problema nenhum faço o patch aqui, eu posso retornar um 200, sem problema nenhum. Isso aqui indica que a minha... o meu desejo de atualizar deu certo.

**[03:37]** Tá? Agora, aqui também, no 201, nós podemos ainda adicionar mais uma sofisticação da nossa linguagem. Posso colocar um header, isso aqui é muito comum, location, e aqui vai ser como que eu vou acessar esse recurso. Então vai ser barra admin, barra customers, ou melhor, estou pensando em customers, mas é products que eu estou. Aqui eu posso usar o template string, e aí eu coloco product.id. Então o que vai acontecer agora? Quando eu criar um novo produto, não só eu tenho a resposta, mas aqui no header, isso aqui é muito comum, location, que pode ser direcionado o cliente para esse endereço aqui.

**[04:39]** Ou eu posso fazer uma chamada para ele, para já poder pegar, sem ter que ficar eu como cliente montando a minha URL. Então aqui a gente já está meio que pensando um pouquinho lá na frente na questão do hypermedia, mas isso aqui não é um hypermedia, isso aqui é apenas uma sofisticação da nossa comunicação, nós estamos criando uma linguagem mais rebuscada para transcrever o que aconteceu, tá? Então, a gente tem aqui o 201 pro caso da criação, pro get 200, ok, eu tô retornando os dados pro pet 200 também, mas se eu tivesse lá com um put, né, poderia ter aquela situação lá de retornar um 200 ou um 201.

**[05:28]** Então olha que legal, o cliente, ah, eu sei que agora foi criou, ah, não, mandei aqui, ele já existia. Sem que você tenha que ficar mudando ali o seu próprio retorno. Então o status code serve para poder pegar um pouco da carga que a gente fica colocando no nosso próprio retorno. Na listagem aqui também o 200, agora vem aqui o delete. A gente está fazendo um product deleted com sucesso. E aí, isso aí está certo? Isso aqui, pessoal, não faz sentido, tá? A gente não pode falar que está errado. Você está retornando aqui, não vai causar nenhum problema.

**[06:14]** Mas sabe quando você está falando que você vai sair para fora? Vai subir para cima? Você está sendo redundante, porque se eu tenho o 200 aqui o sucesso já está aqui é ele que está representando a gente está querendo jogar essa carga pro JSON ou pro formato que você está retornando não tem necessidade nenhuma tá? nós temos um status code que é muito mais inteligente pra poder representar isso aqui. Eu posso fazer um status 204 e colocar um send vazio. Então, agora, quando eu cadastrar um produto e excluir esse produto nós vamos ter uma resposta no content esse status code ele tem a restrição que eu não posso ter BORROWING na minha resposta então normalmente na exclusão você não vai ter nada para retornar a não ser que você queira retornar novamente os dados.

**[07:25]** Às vezes pode ser possível. Aí sim, valeria a pena você usar o OK. Mas desde que seja um dado que represente alguma coisa que seja útil, colocar uma mensagem que foi excluída com sucesso não tem sentido. Não é profissional, não está dentro dessa interface uniforme, entende? Às vezes a gente pode retornar coisas mais relevantes aqui, por exemplo, você tem um delete para um XPTO, às vezes você pode fazer a exclusão de uma coleção de recursos de uma vez, não tem nem que passar um ID ou coisa do tipo. Estou dando um exemplo, né? E aí a gente poderia retornar aqui os metadados.

**[08:22]** Na verdade não precisaria ser nem os metadados aqui, poderia ficar no próprio data mesmo poderia colocar como count deleted, sei lá, eu excluí 200 isso aqui estaria dentro porque estou excluindo vários, é importante que o cliente saiba quantos registros foram excluídos. Então você tem que ter um motivo para poder retornar alguma coisa. E eu já vi muitas pessoas pedirem para poder retornar alguma coisa, porque tem que ter, a não ser que você tenha uma restrição, que um browser antigo não reconheça o 204, e às vezes isso é possível, ou alguma restrição específica que você tem que colocar ali o 200 e tem que colocar alguma coisa, mas aí retorne os dados, faça alguma coisa diferente.

**[09:17]** Colocar excluído com sucesso é justamente colocar uma redundância que o status code 200 já está dizendo que foi feito com sucesso. Então, a gente acabaria replicando esses status codes para todos os outros, também é só questão de fazer a repetição. Mas eu coloquei aqui os três status codes que são os mais utilizados, mas nós temos aqui outros. Quando você está retornando o conteúdo parcial, enfim, depois dê uma lida sobre eles, um pouco mais sobre como utilizá-los, mas em situações específicas é interessante que você use esses outros status codes também. Então show de bola pessoal, vamos seguir a nossa saga, é isso aí e até a próxima.

---

← [Introdução aos status codes](../m06-level-2-http-verbs/f406-m06-a09-introducao-aos-status-codes.md) · [Status code 400](../m06-level-2-http-verbs/f406-m06-a11-status-code-400.md) →
