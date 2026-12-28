---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "API - Interface Adapters"
aula: 21
titulo: "Implementando a listagem default de categorias"
duracao: "11:10"
status: transcrita
conteudo_id: 8085
video_id: "78aaca8d-82ee-46c1-bcf6-11eba51165b6"
temas: []
---

# Implementando a listagem default de categorias

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [API - Interface Adapters](f336-m06-api-interface-adapters.md)

← [Primeiro teste do endpoint de listagem de categorias](../m06-api-interface-adapters/f336-m06-a20-primeiro-teste-do-endpoint-de-listagem-de.md) · [Teste do endpoint de listagem com input](../m06-api-interface-adapters/f336-m06-a22-teste-do-endpoint-de-listagem-com-input.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. E bom, na última aula a gente estava ali fazendo os primeiros testes, na verdade o primeiro teste do nosso endpoint de listagem, o nosso último endpoint que a gente vai estar testando e agora é a aula que a gente vai implementar de fato ele, né? Vou até abrir ele aqui para a gente dar uma olhada. Nosso endpoint de listagem aí, é esse carinha, cadê? Nosso listcategories, vou abrir aqui a fixer também, né? Mas é esse carinha aqui. Ok, né? Que bom, o que eu estou testando aqui, eu passei só categoria, sem passar nenhum input e eu quero que ele me retorne aí, né? O default, que seria paginar por 15, me retornar somente 15, é o que a gente vai testar, então vamos lá.

**[00:45]** Eu vou... na verdade o teste aqui já que está rodando, né? Vamos lá... Ela está passando aqui porque eu ainda não estava com aquele teste, eu acabei tirando ele da listagem para testar mas aqui deu uma falha que é justamente ele, que é ele aqui. SpectraDistribuí 200, né? E acabou vindo 405, né? MethodMatchAllowed. Então vamos lá, vamos criar esse método lá na nossa API. Vamos lá no controller, beleza. Vamos pegar aqui uma base no get, cadê o get? Get, tem uma base aqui com o get? Só para facilitar a nossa vida um pouquinho. Ok, vou colocar esse cara aqui. Na verdade esse get aqui eu não vou precisar do ID, né?

**[01:33]** Então vou precisar desse cara, vai retornar 200, eu não sei se vai retornar 404, acho que não vai, né? Porque pô, mesmo que não tenha, vai retornar uma lista vazia, né? Vai retornar uma lista, na verdade é 200. Mesmo que não tenha itens, a lista vazia é um recurso, então não é 404. Então aqui eu vou dar um list, né? Aqui o fromRoute, na verdade vai vir fromPairing, né? Que vai ser da CacheString se eu não pegar os dados. E aqui vai ser na verdade listCategoriesInput, listCategoriesInput. E aí eu trago esse cara, ok? E aqui esse carinha é o input, né? Aqui em vez de ser assim, eu vou trazer o input pra cá. Input, ok?

**[02:19]** E perfeito, e mando. Vamos ver se agora vai rolar? Vou pegar esses carinhas todos aqui. Opa, ordenei alguma coisa ali errada. E vou mandar ele rodar esse cara. Bom, deu falha aqui, né? Ele falou que esperava 200 e tá vindo um 422. Por que tá vindo um 422? Muito provável, né? Eu passo bastante por esse problema. Ele não tá conseguindo fazer o mapping pra esse cara. Ele não tá conseguindo fazer o bind nesse cara, né? Esse cara aqui tá um pouco complexo aqui, né? Por mais que eu esteja passando o valor de full pra todo mundo aqui, eu não sei bem o porquê que ele sempre dá will. Mesmo que eu passe o valor de full pra tudo, ele não consegue interpretar o que é o que. Então o legal quando for assim, que eu quero ter um objeto ali que às vezes eu não vou passar e eu quero ter os valores de full, eu faço isso aqui.

**[03:17]** Quando eu for colocar no controller é assim. Vou vir aqui embaixo. Ok. Aqui então, né? Eu passei sem parâmetro nenhum. Aí o controller vai conseguir instanciar. Ele vai ver que, poxa, tem um construtor que não tem parâmetro. Por mais que esse aqui seja tudo opcional, né? Então ele deveria entender e pegar esse cara, né? Poxa, se eu não passei nada, é porque tem tudo aqui e já tem os valores de full. Mas beleza. Então os valores de full aí em cima é página 1, né? Número de itens por página 15. De full do search é vazio, de full do search é vazio. E o de full aqui do nosso searchOrder é searchOrder.ask. Ok? Perfeito então. Então agora se eu tentar chamar, acredito que ele vai passar.

**[04:08]** E falhou, né? Vamos ver aqui que falha foi essa. Bom, ah, eu esperava 20 itens, né? E ele encontrou 81. Mas poxa, 81 é meio loucura, né? Porque aqui eu inseri 20, por que 81? A gente já passou por isso lá no teste de integração, que foi a questão da gente não estar limpando, né? A gente não estar limpando o banco ali para estar reutilizando. Então aqui também é o mesmo caso, né? Se a gente vier aqui, no nosso BaseCategory, e vier aqui, a gente está usando o mesmo banco, né? Esse cara aqui, e a gente precisa limpar o banco. Então é isso que a gente vai fazer agora. A gente vai criar um método novo aqui.

**[04:54]** Esse método vai ser o CleanPersistence, para limpar a persistência. Ele vai ser um método que não vai retornar nada. Então não precisa de um return aqui. Na verdade aqui eu vou usar o próprio método de cima, que é o CreateDatabase, CreateDBContext, na verdade. Eu já vou criar um DBContext. Esse aqui é o nosso banco que a gente está usando para os testes. Então eu vou fazer aqui o context. Aí eu vou dar um context.ensureDatabase. E um context.ensureCreated. Por que aqui? Aqui eu estou excluindo tudo e repelendo tudo. Ok?

**[05:41]** E esse carinha eu vou chamar ele sempre a cada teste. E para eu fazer isso, chamar a cada teste, acho que vocês se lembram da gente já ter falado sobre isso aí, lá da outra vez. Vamos lá então. Nesse cara aqui eu vou acabar usando um disposable mesmo, né? Eu não vou fazer ele recriar sempre que eu puxar um context. Até uma outra maneira de fazer e no teste de end-to-end eu costumo fazer isso também, para ele usar o mesmo e quando eu precisar eu vou lá e limpo. O que a gente vai fazer em todo o teste aqui? Então o que eu vou fazer aqui vai ser todos os testes aqui eu vou passar colocando esse cara, ele vai ser a implementação do id disposable. E aí eu vou implementar interface e disposable, cadê ela?

**[06:27]** Ele só colocou aqui num lugar não muito legal, né? Vamos colocar lá embaixo. Ok, disposable. E o disposable vai ser bem simples, o que ele fará vai ser chamar a nossa fixture ponto clean persistence, beleza. Vou até copiar esse carinha aqui, vai ser bem útil aí para os próximos, né? Aqui também no nosso delete category, mesmo caso vou passar um disposable aqui e disposable ok na verdade não vou nem implementar eu jogo lá embaixo e coloco esse carinha aqui. Ok.

**[07:14]** Também no nosso get category mesmo caso vou colocar esse carinha como sendo um disposable vou lá embaixo implementar de fato o disposable. Ok. No list aí, aquele carinha que deu erro também com certeza, ele que deu erro aí, a gente também quer que ele limpe para sempre pegar o banco de dados zerado ali limpinho, aqui eu implemento falo que ele está implementando o disposable. Opa, e disposable. Ok. Perfeito. Vamos lá para o nosso próximo carinha que é o update category, update category test, mesma coisa esse cara implementa o disposable vamos lá embaixo e vamos colocar ele aqui.

**[08:16]** E vamos rodar todos os testes, né? Em tese, agora vai dar certo vamos ver, esperamos que sim e na verdade esse erro foi intencional só para a gente sempre estar atento a esses recursos compartilhados e vamos lá e bom, agora o caos se instaurou aqui, né? Quebrou aqui quebrou ali embaixo, quebrou um cara lá embaixo quebrou uma galera inclusive parece que quebrou um cara até dos outros testes, não tá certo quebrou aqui o delete category enfim, isso aqui já era um pouco esperado também, por que? porque agora eu estou apagando o banco apagando o banco de lá, apagando o banco daqui e esses caras, o XUnit roda e desemparalela, né? Por isso então eles estão rodando em paralelo e estão se quebrando porque um tá apagando o banco enquanto o outro tá tentando ler e assim por diante então o que eu vou fazer vai ser copiar o XUnit runner que a gente já pegou lá embaixo, né? Já já havia feito no nosso teste de integração vou colar ele aqui, o que que ele é?

**[09:15]** nada mais que a gente paralisar esse teste para não paralisar e o máximo de threads paralelas 1, é só para colocar isso para ele parar de ficar rolando em paralelo então se eu venho aqui e rodo todo mundo de novo vamos lá e bom, isso aí agora todo mundo passou, né? e por que passou? Porque agora tá rodando os testes que estão bem independentes, eles usam o mesmo banco? Beleza, usam o mesmo banco de memória mas o próximo só roda a hora que o primeiro terminou e aí o disposable vai fazer limpar o banco a hora que o próximo for rodar, o banco tá zero bala aí ele fica totalmente independente e nenhum outro teste atrapalha ele, então eu posso até rodar aqui algumas vezes e tá tudo certo realmente ninguém vai atrapalhar ninguém aí, beleza então, bom, fechou aí acho que até para não estender muito essa aula, né?

**[10:16]** ficou aí legal, a gente já fez ali a questão do de quando eu chamo sem parâmetros, tá dando certo, né? tá listando o default, que era os 15 itens por página tá bonitinho, a gente já fez esse refactoring aí alterando essa questão aí do tanto paralelismo, né? sem paralelismo, como também fazendo contra o banco, a gente limpa o banco toda vez porque vocês viram lá, né? era para ter 20 itens, tinham 81 ou seja, todos os itens que o cara tem em outros testes estavam lá ainda isso não é legal, é legal que cada teste tenha seu cenário totalmente ali independente e separadinho dos outros então, agora tá tudo certo aí e bom, perfeito, nas próximas aulas a gente pega para ir um pouco mais a fundo aí nos testes e na implementação que for necessária a mais aí da nossa listagem, beleza?

**[11:04]** bom, espero que vocês tenham gostado, né? muito obrigado por estar comigo em mais uma aula e até a próxima aula, abração, hein? Valeu!

---

← [Primeiro teste do endpoint de listagem de categorias](../m06-api-interface-adapters/f336-m06-a20-primeiro-teste-do-endpoint-de-listagem-de.md) · [Teste do endpoint de listagem com input](../m06-api-interface-adapters/f336-m06-a22-teste-do-endpoint-de-listagem-com-input.md) →
