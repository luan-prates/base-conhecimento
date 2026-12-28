---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "GraphQL"
aula: 3
titulo: "Criando query de listar categorias com graphql"
duracao: "05:24"
status: transcrita
conteudo_id: 11162
video_id: "bc410a4e-15ab-413f-b74f-17f7f60b0681"
temas: []
---

# Criando query de listar categorias com graphql

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [GraphQL](f339-m10-graphql.md)

← [Criando types no graphql](../m10-graphql/f339-m10-a02-criando-types-no-graphql.md) · [Testando graphql com client do postman](../m10-graphql/f339-m10-a04-testando-graphql-com-client-do-postman.md) →

## Transcrição

**[00:00]** Então agora nós vamos criar a nossa Carry, justamente para retornar dados. Vamos começar retornando todas as categorias. A gente tem o nosso diretório GraphQL, ficou bem organizadinho aqui. Eu vou criar um novo diretório aqui, dentro de GraphQL, chamado Carry. Vamos ter, por exemplo, um Category Carry. No caso, Categories Carry. Definir uma lista escala. GraphQL. Carry.

**[00:45]** Ficou errado aqui. Ok. Beleza. Category Carry. Aqui ele extende de Carry. Esse Carry vem desse suporte. Muito cuidado para importar esses carinhas aqui. Beleza. E o que a gente precisa fazer? A gente vê por que está dando erro. Então vamos implementar esse cara aqui. Depois a gente vê por que está dando erro, mas não tem erro não. A gente cria aqui um Protected, com os atributos. Então, Atributos.

**[01:31]** Domain e Prescara, só para identificar ele. Chama de Categories, já que retorna todas as categorias. Podemos relacionar com o Model aqui também, não faz sentido nenhum relacionar com nenhum Model. Aqui eu vou falar com qual Type que a gente vai trabalhar, porque aquele Type a gente criou na última aula. Então a gente define aqui um método. Chama Type. Ficou mais fácil, retorna um tipo Type. Já importou ele para mim certinho. Beleza. Aí nesse Type, a gente retorna aqui um GraphQL. Esse GraphQL aqui. Esse importou o lugar certinho. Onde eu passo um Type. Qual que é o Type? Simplesmente a gente passa o nome do Type. Que é Category. A gente cadastrou ele com o nome de Category.

**[02:16]** O nosso Type está definido. E agora, simples assim, a gente cria um método aqui. Chamado Resolve. Resolve. Ele não me ajudou a completar aqui, não tem problema. Comprova que Func resolve. Aqui nesse cara a gente recebe um float. E um x. Esse x aqui a gente vai utilizar depois para pegar os argumentos. Ou seja, pegar os parâmetros que eventualmente a gente recebeu. Beleza. Vamos ver se eu consigo abrir o Resolve.py. Não consegui, não tem problema. Enfim, no Resolve é onde a gente retorna um Array com os dados. No formato de Adobe GraphQL. Porque aí ele já converte esses dados de que a gente precisa.

**[03:01]** Resolve, esse args aqui, é basicamente os parâmetros que eu posso receber. Filtros, etc. A gente vai explorar isso. Então agora vamos começar nossa brincadeira. Eu vou criar aqui um construtor nesse cara. Vamos criar aqui. Só para injetar nosso UseCase. O nosso find. UseCase, porque com isso eu faço todo aquele bind, tudo que eu preciso. E aqui eu vou declarar a propriedade direta. Declaro como Protected. O tipo dela. E é o nosso UseCase. Maravilha. Importou aqui o nosso UseCase bonitinho. Perfeito. Pode jogar isso aqui para mim de baixo. Acho que fica melhor assim.

**[03:49]** Pronto. Então a gente tem nosso UseCase ali. E agora para pegar todo o nosso response. Pega o nosso DisuseCase. O nosso método execute. Nele a gente precisa passar um DTO. Então aqui a gente passa um new input. Que é GuardsDTO. Aqui a gente passa o parâmetro filter. Por enquanto passa vazio. E aqui no nosso response a gente tem o item. Então basta simplesmente usar o return. ResponseItems. São todos os itens que o nosso UseCase retorna para a gente. Se eu precisar do total, a gente tem aqui um total. Enfim, eu não preciso do total, só preciso disso aqui. E está perfeito.

**[04:36]** Pronto. Esse cara está criado. Então agora o que a gente faz? A gente define a nossa query. Então eu vou lá na nossa config. Acho que é o nosso Qrfl. E nós temos aqui a nossa query. Então eu dou um whalers para ela. Uma dica. E eu passo o namespace desse carinha que a gente acabou de criar. Então só isso. E nada mais. Então com isso a gente já está habilitado agora. Vamos ver se vai tudo certo, se eventualmente tem um erro. E a gente já está habilitado para trabalhar justamente com o GraphQL aqui. Vamos finalizar e na próxima aula a gente vem e simplesmente testa e se eventualmente tem algum bug, a gente vai e já corrige.

**[05:22]** Isso aí e bora para a nossa próxima aula.

---

← [Criando types no graphql](../m10-graphql/f339-m10-a02-criando-types-no-graphql.md) · [Testando graphql com client do postman](../m10-graphql/f339-m10-a04-testando-graphql-com-client-do-postman.md) →
