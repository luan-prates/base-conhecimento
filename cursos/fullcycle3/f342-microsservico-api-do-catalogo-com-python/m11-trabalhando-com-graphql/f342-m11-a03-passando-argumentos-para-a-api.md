---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Python ( Back-end )"
modulo: "Trabalhando com GraphQL"
aula: 3
titulo: "Passando argumentos para a API"
duracao: "04:20"
status: transcrita
conteudo_id: 15043
video_id: "b927b8b8-69cb-4d26-a5df-46eaeb6c40e6"
temas: []
---

# Passando argumentos para a API

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Python ( Back-end )](../f342-microsservico-api-do-catalogo-com-python.md) › [Trabalhando com GraphQL](f342-m11-trabalhando-com-graphql.md)

← [Implementando o resolver get_categories](../m11-trabalhando-com-graphql/f342-m11-a02-implementando-o-resolver-get-categories.md) · [Suporte ao Pydantic](../m11-trabalhando-com-graphql/f342-m11-a04-suporte-ao-pydantic.md) →

## Transcrição

**[00:00]** E agora só falta a gente conseguir passar argumentos para a nossa API, né? Então a gente gostaria, por exemplo, de chamar aqui todo esse page per page. Opa, não sei o que eu fiz aqui. Eu cliquei em algum lugar que abriu um menu. Pronto. Page per page, sort direction. Gostaria de passar isso, ou melhor, permitir o meu cliente passar isso ao chamar aqui os nossos catégoros. Tá bom? Ah, acabei de perceber que isso aqui é a documentação. Ah, legal, não sabia disso. Olha, você pode ir clicando e ele vai mostrando o que é um desses campos aqui. Bem legal mesmo. Acabei de descobrir isso, não sabia, tá? Então, descobrimos aqui juntos. Se você deixar o mouse em cima e clicar, ele vai mostrar a definição de cada um desses tipos. Muito bacana, muito bacana mesmo. Mas voltar aqui para o nosso resolver e a gente quer passar argumentos para ele. Então isso é legal que mais uma vez é muito, muito simples. A gente vai simplesmente passar aqui page... Não vou nem te passar só para facilitar, tá bom? Page, per page, port, direction e cada um deles tem o seu default, né? Um por default, o per page é o default, pagination size, size por default. UpperPage é o default pagination size por default.

**[01:07]** Estou fazendo alguma coisa errada. Deixa eu ajustar aqui. SortDirection.axe. Perfeito. E sort igual ao string, ao nono na verdade, na verdade né padrão ótimo e aí só deixa o formatar bonitinho ele tá nos espaços aqui que não era para ter ótimo então tô aqui tô aqui com todos os argumentos padrões tá bom é claro que você pode adicionar de página aqui também sem problema nenhum não vou adicionar agora só para gente ganhar um pouquinho de tempo e uma uma vez que eu passo, e faltou o search, né? Na verdade o sort é o category sortableFields.name, né? Perfeito, então importar esse cara aqui.

**[01:58]** Beleza, e o search mais string onone é igual a none por default. Acho que agora está tudo certinho. Então mais uma vez muito parecido com aqueles nossos, onde que a gente estava? Independences eu acho. Nossos common parameters que a gente passou para a nossa rota do FastAPI, mas aqui simplesmente para passar para um resolver para o nosso servidor graphical entender que ele permite que o usuário passe esses argumentos, basta a gente adicioná-los aqui na chamada da nossa função, tá bom? Como argumentos da nossa função. E é claro que tudo que eu preciso fazer agora é só adicioná-los aqui, passando para o nosso use case, para o input do nosso use case. Olha que legal. Page-by-page sort direction, tudo direitinho. E agora, se tudo deu certo, a gente pode voltar aqui e não só... Vou dar um reload rapidinho...

**[02:45]** Está demorando, talvez eu tenha errado alguma coisa... Ah, faltou annotation... Ah, tá, perdão. A gente tem que ter annotation sim, tá bom? Isso é interessante. Como ele utiliza a tipagem justamente para saber quais os tipos são permitidos ou não, a gente é obrigado aqui a definir o tipo de cada uma dessas coisas. Então aqui, ó, categoria SortableFields Direction é Sort Direction. Ajustar aqui. Perfeito. Então eu tenho sim que ajustar a tipagem deles, tá? Tinha esquecido disso. Vamos ver se agora vai. Dei um reload, funcionou. Continua funcionando como esperado, tá bom, de antes. Mas a diferença é que agora eu posso passar aqui, ó page, e aqui é dois pontos, tá não estamos programando em pad, estamos programando em fastpi, page 1, por exemplo e acredito que não vai mudar nada, eu estou realmente na página 1, mas se eu botar página 2, você vai ver, ó, página 2 e não vem ninguém, mas se eu botar página 2 e per page 2, por exemplo, você vai ver que, olha, trouxe os dois elementos que estão na página 2.

**[03:46]** Vamos ver aqui o da página 1. Maravilha. E aí, se a gente quiser, por exemplo, fazer uma busca, eu quero buscar por filme. Olha que legal. Trouxe exatamente o nosso objeto de filme. Então, olha que sintaxe simples, está vendo? O nosso cliente consegue aqui fazer buscas, de acordo com os dados que ele quer, especificando, passando os parâmetros de paginação, ordenação, filtragem e busca aqui também. Isso tudo é feito simplesmente com a tipagem aqui do nosso Resolver. Então, eu acho muito, muito simples a utilização dessa Strawberry, por isso que eu achei legal trazer para vocês e espero que tenha ficado claro até agora.

---

← [Implementando o resolver get_categories](../m11-trabalhando-com-graphql/f342-m11-a02-implementando-o-resolver-get-categories.md) · [Suporte ao Pydantic](../m11-trabalhando-com-graphql/f342-m11-a04-suporte-ao-pydantic.md) →
