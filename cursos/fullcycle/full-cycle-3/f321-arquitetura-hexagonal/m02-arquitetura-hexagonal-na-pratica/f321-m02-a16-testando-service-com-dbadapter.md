---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura hexagonal"
modulo: "Arquitetura Hexagonal na Prática"
aula: 16
titulo: "Testando Service com DbAdapter"
duracao: "09:46"
status: transcrita
conteudo_id: 7008
video_id: "890804f9-867e-4a7f-9234-a42b8e71e682"
temas: []
---

# Testando Service com DbAdapter

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura hexagonal](../f321-arquitetura-hexagonal.md) › [Arquitetura Hexagonal na Prática](f321-m02-arquitetura-hexagonal-na-pratica.md)

← [Testando método Save](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a15-testando-metodo-save.md) · [Considerações sobre adapters](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a17-consideracoes-sobre-adapters.md) →

## Transcrição

**[00:00]** Bom pessoal, chegou a hora da gente testar o nosso adaptador de forma geral o que que isso significa? Nós vamos poder, por exemplo, pegar o nosso serviço que a gente tem e utilizar esse nosso serviço para que nós possamos integrar com o nosso adaptador de produto, legal? Para facilitar um pouco a nossa vida aqui somente para dar o gostinho de toda a parada aqui pra gente, o que que nós vamos fazer? Eu vou criar uma passinha aqui, temporária, não precisa nem ser temporária vou criar um arquivo main aqui pra gente brincar, tá? main.go vou botar aqui esse cara aqui, é um pack de main, vou criar uma função chamada main aqui pra gente trabalhar, legal? E agora, nessa função main, a gente vai ter que fazer o seguinte, a gente vai ter que chamar alguns caras aqui, a gente precisa utilizar o nosso método, o nosso cara de DB, então vou fazer o seguinte para a gente trabalhar aqui para ficar um pouco mais fácil vou criar o nosso, deixa eu falar que a gente tem um DB vamos aqui no nosso main e nesse DB que a gente tem, a gente vai utilizar o SQLite então a gente está criando aqui a conexão com o banco de dados

**[01:42]** maravilha? Agora que a gente tem a conexão com o banco de dados, o que que a gente vai fazer? A gente vai criar o nosso adaptador de produto, né? Então eu vou chamar esse cara aqui de produtDB, que vai ser igual a produtDB onde eu passo o meu banco de dados aqui, eu tenho o new produtDB? Tenho, né? Não sei porque eu tô trabalhando assim, vamos lá, pera aí produtDB é igual, dois pontos igual a new produtDB, onde eu passo o banco de dados, agora sim, show de bola, então agora a gente tem o nosso adaptador pronto aqui também, tá? O nosso produtDB adapter, né? Vou até colocar aqui, adapter pra não misturar aqui pra gente, agora que a gente tem o nosso produtDB adapter ele está colocando o DB2 aqui, tá? Porque tem dois DBs, tá? Então só pra não gerar nenhuma confusão, então eu vou colocar o seguinte agora, agora a gente tem que chamar o nosso service, então eu vou colocar service, vou chamar aqui o productService, dois pontos igual a new productService, ele não tem new productService, ele não tem, cadê o nosso service aqui?

**[03:25]** Application, productService, ele não tem, né? O nosso cara não precisa, não tem problema, eu vou criar aqui, vai funk new productService, é isso aí, onde ele recebe um persistence e ele retorna um product em productService aqui pra gente, e agora aqui eu vou dar um return em productService, que tem um persistência que a gente passou aqui, agora fica melhor pra gente trabalhar, então vou colocar aqui ó, new productService, onde eu vou passar o meu product adapter aqui pra ele, e agora galera, agora é a hora que a gente vai brincar, por quê? Porque a gente pode simplesmente fazer o seguinte, eu posso trocar esse cara pra DB.SQLite, por exemplo, posso chegar aqui no nosso terminal, que a gente fez aquela hora, e executar aquela operação de create, tá? Então vamos lá, touch a DB.SQLite, SQLite, SQLite3 aqui, que é DB.SQLite

**[05:14]** e agora a gente vai fazer a criação da tabela, da bendita tabelinha aqui ó, criei, ponto tables, trouxe aqui a nossa tabela de produtos, e agora simplesmente vamos ver se ele consegue criar um novo produto pra gente, perceba galera, agora é a hora que a gente realmente queria trabalhar, porque se a gente olhar o productService, a gente coloca o nome e o price e ele vai criar aqui pra gente, então vamos lá, productService.create, eu vou passar o nome de productExample, tá em inglês e português né, e o price desse cara é 30, legal? Vou rodar esse camarada aqui, e vamos ver o que vai simplesmente acontecer aqui com a gente, eu vou dar até um go run aqui, não, não vou dar um go run, vamos ver se ele consegue rodar pela ideia mesmo ele só deu um build aqui pra gente, eu vou fazer o seguinte, eu vou criar uma outra aba aqui pra gente, vou dar um docker exec, e agora vou dar um go run main.go, rodou, agora eu vou dar um select asterisco from products, aquela hora que eu rodei o main ele rodou então, show de bola,

**[06:56]** olha só que bacana galera, a gente conseguiu então fazer essa parada funcionar, agora eu quero fazer algumas modificações, então o que eu vou fazer, eu vou colocar aqui o product, normal, virgula, não quero pegar o erro tá, to preguiçoso, e eu vou fazer o seguinte, agora o que eu vou fazer agora aqui com essa parada, vou fazer o seguinte, eu vou receber o produto aqui pra mim, depois que eu criar, e depois que eu criar esse produto, eu quero alterá-lo, então vou colocar product ponto, aqui eu consigo pegar get name etc etc, show de bola, agora eu quero fazer o seguinte, melhor, eu vou pegar um novo produto, melhor assim, vai ficar melhor, ele vai criar um cara, eu vou fazer o seguinte, eu vou colocar product service ponto, aqui, disable tá difícil hoje em wesley, eu vou colocar aqui, disable, e eu vou passar esse nosso product aqui, mas ele já tá disabled né, ele já tá disabled, deixa eu ver se ele já tá disabled, é disabled que ele tá, tá disabled, eu vou dar um enable aqui pra ele, enable

**[08:40]** aqui esse cara aqui pra gente, show de bola, e agora na hora que eu dou um enable, esse cara tem que aparecer enable aqui, então vamos rodar esse cara aqui ó, vou rodar uma vez, rodou, agora tem que aparecer mais um produto e ele como enabled, vamos ver, olha aqui, mais um produtinho aqui, como enabled aqui pra gente, então galera olha só que maneiro, a gente agora consegue criar e fazer essas alterações aqui que a gente tem, a gente não criou um método update de forma geral, mas galera a gente conseguiu fazer o que a gente estava querendo até o momento, e no próximo vídeo eu vou fazer algumas considerações tá, esse é um adapter só que a gente criou, que foi um adapter de banco de dados pra gente conseguir salvar né, então isso tá do lado direito da coisa né, mas vamos fazer algumas considerações finais no nosso próximo vídeo, vamos lá.

---

← [Testando método Save](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a15-testando-metodo-save.md) · [Considerações sobre adapters](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a17-consideracoes-sobre-adapters.md) →
