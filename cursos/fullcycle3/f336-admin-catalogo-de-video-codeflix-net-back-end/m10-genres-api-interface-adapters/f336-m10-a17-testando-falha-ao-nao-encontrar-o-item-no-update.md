---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres API - Interface Adapters"
aula: 17
titulo: "Testando falha ao não encontrar o item no update"
duracao: "08:59"
status: transcrita
conteudo_id: 8766
video_id: "481e8b48-8b72-405b-b8db-2a2e93f68a0d"
temas: []
---

# Testando falha ao não encontrar o item no update

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres API - Interface Adapters](f336-m10-genres-api-interface-adapters.md)

← [Implementando o endpoint de update](../m10-genres-api-interface-adapters/f336-m10-a16-implementando-o-endpoint-de-update.md) · [Testando os relacionamentos no update](../m10-genres-api-interface-adapters/f336-m10-a18-testando-os-relacionamentos-no-update.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. E nessa aula aqui a gente vai dar prosseguimento aos nossos testes. Na última aula a gente fez o nosso teste do update. O update está rodando belezinha. Se eu venho aqui e rodo o nosso update, ele é um update simples, né? Criei uma entidade ali, salvei ela diretamente no banco, rodei ali a minha aplicação, bati lá no update, verifiquei se a entidade estava realmente atualizada, depois estava. Então está passando bonitinho, a gente rodou aqui, passando belezinha, certo? Então vamos para o nosso próximo teste. O que é que vai ser o próximo teste válido aqui? Na verdade, para a gente acabar verificando todos os cenários, o próximo teste é se chegar lá uma ID de uma entidade, uma raiz de agregação ou uma entidade de genre que não existe. O que a gente faz? A gente vai retornar um error, vai retornar um error detail do próprio .NET.

**[00:51]** Então vamos trazer esse cara aqui, criar um segundo cara. Na verdade não é um throws, porque agora eu estou verificando o retorno, então não é um throws. É um problem details. É isso que eu espero. Coloco aqui também. O que eu farei então? Bom, vou ter o genre, vou cadastrar, porém aqui eu não preciso de um target genre. Eu posso só fazer um cara randômico, um guide randômico, então vou colocar aqui um var Guide, na verdade, randomGuide vai ser igual a um guide.newGuide Vamos importar esse cara. Calquei no system.

**[01:51]** Aqui o randomGuide vai ser o que a gente vai passar no nosso input. Na verdade o nosso input não, a gente vai passar aqui na nossa rota. O input da API não leva esse carinha. Beleza, então aqui eu vou ter esses dois caras, o getValueGeneralName, getRandomBoolean, para ser ativo ou não. E aqui eu vou passar um guide random, só que esse guide já não vai existir. Acabei de gerar ele e vai ser impossível ele bater ali. Há uma probabilidade muito, muito baixa entre bilhões e bilhões. Um em tantos bilhões que jamais vai acontecer de eu ter gerado o guide antes batendo com esse cara. Então beleza, a gente vai testar. E aqui no output já não vai ser mais um API response com genre model output.

**[02:38]** Vai ser um API response com um programDetails. Details. Ok, usando o AscNet mesmo. Beleza. Então até aqui eu espero que a response should not be null. Ok. ResponseStatusCode. Realmente eu espero que seja 404. 404 na verdade. 404 not found. Not found. Ok. Output should not be null. Belezinha. O output também não tem mais... Tem o data que a gente colocou, porém aqui vai ser um problemDetails. Então eu espero que ele venha com o nosso title sendo a nossa category. Not found. Então vamos ver.

**[03:23]** Output. Category não. Na verdade agora a gente já está no genre. Genre. E perdão. Category. Ok. Genre. E aqui eu coloco o genre específico. Na verdade o ID. RandomGuide. Not found. Ok. Aqui também o type. Eu espero que seja um type. Not found. Posso apagar as carinhas aqui porque eu não preciso verificar. E aqui também o type. Espero que seja um not found. Not found. Ok. E vamos ver aqui o que mais a gente pode estar verificando. Status.

**[04:10]** Esse status é um inteiro, não é? ProblemDetails. Só para verificar se o status também está batendo. Na verdade aqui... Perdão. Acabei colocando atribuição de valor. Na verdade should... be... esse cara. Aqui também should be... pronto. Should... be... Opa! Should be... esse carinha aqui. Not found. Só deixar aqui que eu não precisava disso, né? Ah, o tipo só... se for not found. E o status, né? Também should be... e bater com o status 400. Pronto. Should... be...

**[04:57]** Vamos trazer aqui esse cara. Tem que bater com esse cara. Na verdade aqui eu já acho que vai ser int, né? Ok. Vamos ver se é isso mesmo. Se vai dar certo. Vou dar. Vamos lá. Talvez se quebre, né? Alguma frase ali eu posso ter... não colocado exatamente como vai vir. System. No reference. Object reference. Not set instance of object. Será que ele não vinha num... num data? Deixa eu somente ver aqui como que o... como que a gente fez um category, né? Porque eu acho que talvez não vinha dentro do data mesmo, né?

**[05:42]** Do API response. Vamos só ver aqui o nosso update category. Vamos só confirmar como que está realmente lá o nosso filter. Quando não encontra... É, API response. Opa, não. Esse aqui é o que encontra. Vamos lá pro... Undername, update category, error and not found. Esse cara mesmo. Ah, é verdade. Ele já retorna, né? Um problem details. Ok, então. Certo. Então vamos voltar aqui. Bora. E nesse carinha... o patch, ele já vai retornar um problem details. Ele não vai retornar um data, né? No data response. Então aqui eu posso trancar esse caso.

**[06:32]** Bom, em tese agora, então... já vai... ir melhor. Vamos ver. Belezinha. Bom, o problema aqui agora foi somente questão de texto, né? Esperava que o título fosse general, tal, not found. Mas o que veio foi apenas not found. Ah, é verdade. Esse cara aqui não é o title, né? É o message, eu acho. Message details. Detail. E o título realmente é not found. Título. Mas é not found. Ok.

**[07:18]** Só pegar aqui novamente do category pra gente... deixar uma base aqui do que a gente testou lá. Esse cara aqui é... Error and not found. Ok. Get example. Category this. Ok. Persistence. Insert list. Ok. Então é o problema de details. A gente verificou realmente o title, o type, que é o que a gente verificou também. O status e o detail. É tudo que a gente verificou ali. Então tá certinho. Vamos ver se agora vai. Vamos rodar. E... Vamos ver se rodou. Perfeito. Tá passando então. Nesse teste aqui, nessa aula, a gente ia fazer apenas esse teste.

**[08:07]** Na verdade a gente fez esse teste. E pra não ficar muito longo, na próxima aula a gente parte para o próximo teste. Que vai ser o teste também de beleza. E se eu alterar relacionamentos. A gente fez aqui beleza. O update comum ali fez update. A gente fez um update não existindo. Ele nos retornou erro, conforme era esperado. Na próxima aula a gente parte pra fazer ali um update com relacionamentos. Beleza? E aí a gente verifica como que vai ser focado o relacionamento. E depois a gente verifica também a questão do erro de relacionamento. Beleza? Quando eu passo uma ID de categoria que vai ser relacionada a esse gênero. Mas aquela categoria é uma ID inválida. O ID que eu passei não existe. E aí é pra fazer algo parecido com o que eu vi aqui. Uma exception aí que se traduzirá em um problema determinado chegando pra gente.

**[08:54]** Beleza? Bom, muito obrigado por estar comigo mais nessa aula. E até a próxima. Abração. Valeu.

---

← [Implementando o endpoint de update](../m10-genres-api-interface-adapters/f336-m10-a16-implementando-o-endpoint-de-update.md) · [Testando os relacionamentos no update](../m10-genres-api-interface-adapters/f336-m10-a18-testando-os-relacionamentos-no-update.md) →
