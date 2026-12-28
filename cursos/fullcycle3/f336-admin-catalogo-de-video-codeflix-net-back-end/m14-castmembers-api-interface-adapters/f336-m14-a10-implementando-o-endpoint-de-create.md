---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "CastMembers API - Interface Adapters"
aula: 10
titulo: "Implementando o endpoint de Create"
duracao: "07:34"
status: transcrita
conteudo_id: 9165
video_id: "34845d76-f500-4afd-a80d-9d2560d96de5"
temas: []
---

# Implementando o endpoint de Create

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [CastMembers API - Interface Adapters](f336-m14-castmembers-api-interface-adapters.md)

← [Teste do Endpoint de Create](../m14-castmembers-api-interface-adapters/f336-m14-a09-teste-do-endpoint-de-create.md) · [Testando a validação do Create](../m14-castmembers-api-interface-adapters/f336-m14-a11-testando-a-validacao-do-create.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal! Seja muito bem-vindo, muito bem-vindo a mais uma aula. E vamos dar prosseguimento aí, né? A nosso Create, né? A gente fez o teste já do Create, do Cache Member, né? E agora a gente vai partir pra implementar o Endpoint, né? Do Create. Então vamos lá. A gente volta aqui no Cache Member Controller. E a gente vai criar o Create aqui então. Vou criar aqui em cima, né? Porque o Create... Seguindo aí a... Primeiro a gente cria, né? Depois a gente busca, depois a gente deleta. Então eu vou criar o Create primeiro. Não existe uma ordem não, mas eu sempre coloco ele antes do restante. Então o Create é o HTTP POST, né? Então, ok. É o HTTP POST. O que ele recebe, né? De parâmetro? Nada. A gente só vai bater na rota, que é a rota Cache Member, né? E aí a gente não precisa, porque o nome do Controller já é o nome da rota.

**[00:47]** Então não precisa colocar nada. Poderia fazer só isso aqui também, ok? Perfeito. E quais as respostas, né? O Produce Response. Quais os tipos de respostas? Primeiramente, né? Vai ser o tipo do retorno ali do Payload. Vai ser o nosso Response. API Response. Com o nosso... Cache Member Output Model. Na verdade, Cache Member Model Output. Cache Member Model Output. Esse é o nosso retorno, ok? Deixa eu ver se eu preciso trazer algo aqui. Ele está reclamando. Aqui, acho que é porque eu preciso de Status Code também, né?

**[01:33]** Aqui, Status Code. E bom, quando ele cria, ele vai me retornar um 201 Created. Ok. Certo, é isso então. E aqui também, a gente não vai fazer muitos testes, né? Referente às validações, porque a gente já fez esses testes ali no User Case. Mas a gente pode colocar também que ele também pode retornar um 400, né? Na verdade, um 422. 422. Opa, na verdade, 422. Unprocessable Entity com um Problem Details. Para indicar que, poxa, não conseguiu... Não conseguiu ali verificar o... Na verdade, alguma... Alguma regra ou, enfim, alguma coisa ali não era processável ali no que veio, né?

**[02:18]** Então, vem aqui. Problem Details. Isso. Bom, é isso então que a gente pode retornar. E agora vamos criar, então, o nosso carinha, né? Nosso Endpoint aí. Que vai ser Public mesmo. Async, Test e Action Result. Ok. Action Result. Belezinha até aqui. E a gente vai ter aí um Create, então. Create. Ok. E o que a gente vai receber no Create vai ser um... Vai ser idêntico ao que a gente recebe no User Case, né? Eu vou colocar aqui o From Body. From Body. Que vai ser um Create Cast Member Input.

**[03:03]** É o que eu vou receber. Eu vou chamar ele de Input. Ok? E eu também vou receber o nosso Cancellation Token sempre, né? Cancellation Token. Beleza. Bom, vou quebrar aqui, então. Só para a gente ver. Tá reclamando ali porque a gente não colocou nenhum retorno ainda, né? Então, bom. O que esse cara pode retornar aí para a gente, né? A gente vai primeiro mandar para o Mediator e depois retornar um Create, se ele criar, né? Então, vamos lá. Vamos primeiro chamar o Mediator, então. Output. Na verdade, eu vou por var Output igual a Output. E a gente chama o nosso Mediator, que está aqui. Mediator.send. E a gente envia o nosso Input, que veio pelo Body. Input.

**[03:48]** E a gente também envia o Cancellation Token. Beleza. E aqui, a gente retorna o OK Output. Na verdade, não OK, né? Created At. A gente vem aqui. Created At Action. Na verdade, eu acho que nem precisa do At Action, né? Só o Created At. Não, o Created At Action, sim. Então, o Created At Action, o que eu faço? Primeiro, eu falo qual que é a Action, né? Que vai ser Name Of. Por enquanto, eu vou passar a Create. Mas, na verdade, depois a gente vai passar... Ah não, já tem o Get aqui, né? Já tem o Get. Então, vai ser a Get. Vai ser essa Get By ID. OK. Name Of. Get By ID. Eu acho que é o Name Of, que a gente coloca assim. Deixa eu só confirmar.

**[04:33]** Eu acho que é o Name Of, sim. Name Of. OK. E aqui, também, né? O Object. Eu faço só um new ID, que é o parâmetro que eu passo, né? Pra ele passar nessa rota. Porque, na verdade, o Created At Action vale como... Eu vou dar o retorno, mas eu também vou falar qual rota que o... Quem chamou pode bater pra pegar mais detalhes sobre aquilo que eu criei. Então, é na rota Get By ID. Onde o ID aqui vai ser o ID do Output, né? Output. O nosso ID. Output ID. E aqui, também... A gente coloca, então, o retorno aí dele. Que veio no Output. Só que, na verdade, a gente coloca o retorno do API Response.

**[05:20]** Inclusive... Ah, mas aqui a gente colocou já. Então, é new API Response. API Response. E nesse API Response, a gente avisa aqui que o tipo dele vai ser o nosso... Cache Member Model Output. E aqui é o Model Output. Output. Beleza? Então, ok? Tudo belezinho? Ele tá respondendo aqui? Vamos só ver o que ele tá falando. Que tá vermelhinho aqui. Returns the Created At Action Result for Response. Ok. Mas ele não tá me falando o que vamos ver esse martelo em que ele fala.

**[06:08]** Add Argument Route Values. Action Route Values. É, eu entendi por que ele colocou pra eu adicionar. Não precisava adicionar, não. Mas aqui ele tá vermelhinho. Eu não tô identificando por que ele tá falando aqui que tá vermelhinho. Mas, bom, acho que tá tudo certo aqui. Eu acho que é só o Richard, porque... Ele não tá nem avisando por que ele tá vermelho. Mas tá tudo certo. Vamos rodar aqui o nosso teste então pra ver? Venho aqui no teste. Roda aqui o teste do Pieris. Vamos ver. Tchá, tchá, tchá. Vai rodar.

**[07:02]** Rodou ou não rodou? Parece que ele tava buildando. Agora eu não sei se ele rodou. Deu erro. Ah, não vai rodar agora. Boa. Ok. Rodando. E... Bom, passou. Beleza. Criou. Aí a gente já verificou no banco. Já deu tudo certinho. Então tá aí. Tá criado o nosso Cached Member. Ok. Nosso endpoint de criação de Cached Member tá aí. Na próxima aula a gente vai dando prosseguimento aí aos endpoints então. Beleza. Muito obrigado por estar comigo e até a próxima aula. Valeu, hein!

---

← [Teste do Endpoint de Create](../m14-castmembers-api-interface-adapters/f336-m14-a09-teste-do-endpoint-de-create.md) · [Testando a validação do Create](../m14-castmembers-api-interface-adapters/f336-m14-a11-testando-a-validacao-do-create.md) →
