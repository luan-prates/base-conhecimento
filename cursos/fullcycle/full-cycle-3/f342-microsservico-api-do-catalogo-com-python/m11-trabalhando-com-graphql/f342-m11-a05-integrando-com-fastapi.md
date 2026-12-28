---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Python ( Back-end )"
modulo: "Trabalhando com GraphQL"
aula: 5
titulo: "Integrando com FastAPI"
duracao: "03:00"
status: transcrita
conteudo_id: 15045
video_id: "a41e8f6d-8401-4480-b04f-4ef42ea2a851"
temas: []
---

# Integrando com FastAPI

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Python ( Back-end )](../f342-microsservico-api-do-catalogo-com-python.md) › [Trabalhando com GraphQL](f342-m11-trabalhando-com-graphql.md)

← [Suporte ao Pydantic](../m11-trabalhando-com-graphql/f342-m11-a04-suporte-ao-pydantic.md) · [Testando a API GraphQL](../m11-trabalhando-com-graphql/f342-m11-a06-testando-a-api-graphql.md) →

## Transcrição

**[00:00]** Pessoal, então agora a gente tem basicamente a nossa API rodando na porta 8001, ok? Ou melhor, o nosso servidor GraphQL rodando aqui. E a gente também tem a nossa própria API REST rodando aqui na porta 8000. Está vendo? Expondo aqui o data e tudo mais, como esperado. Inclusive, você está vendo que a resposta delas é um pouquinho diferente. Não tem nenhuma obrigação em ser o mesmo contrato, tá? Isso vai depender da sua decisão, mais uma vez, dessa camada aqui de fora decidindo o que você vai expor ou não para o seu cliente, permitir o seu cliente ver ou não, dependendo da interface. Às vezes é um sistema interno que pode ver mais coisas, às vezes é um sistema externo que você quer expor menos dados. Enfim, isso é uma decisão de design da arquitetura do seu sistema como um todo. Mas o legal é que a gente pode ter de certa maneira essa mesma porta, 8000 digamos assim só que com uma rota para fazer consultas GraphQL para isso a gente vai simplesmente utilizar, fazer o seguinte a gente vai criar aqui, a gente já tem o nosso esquema definido eu vou criar um novo roteador então olha só, GraphQL, vamos chamar de GraphQL App deixa eu escrever direito aqui App, GraphQL, vamos chamar de GraphQL App deixa eu escrever direito aqui, app igual GraphQL Router isso aqui você importa de strawberry.fastapi faz parte da biblioteca que o Strawberry disponibiliza para integrar com a FastAPI tá bom? Então é um router igual aos outros routers que a gente fez para Cast Member, Genre, Video e tudo mais, e aqui a gente passa para ele o nosso esquema, perfeito?

**[01:27]** E lá no nosso arquivo main.py, onde a gente importava os routers, a gente vai fazer um app.includerouter, GraphQL router prefix igual a GraphQL. Pode colocar o prefixo que você quiser, mas normalmente o GraphQL é o que faz sentido. E vamos importá-lo, ah não, vai ter que importar manualmente source, infra, api, GraphQL, schema, import eu chamei de GraphQL app, né? Vamos chamar de router, né? GraphQL router, talvez faça mais sentido import o nosso GraphQL router então agora, se o seu servidor estiver rodando direitinho você consegue vir aqui agora, perceba que eu estou na porta 8000 talvez o link esteja muito pequeno para vocês, mas aqui eu estou em localhost 8000, e agora eu posso ir em GraphQL você vai ver que ele expõe aquela mesma interface para mim, então eu tenho, vou copiar por exemplo essa minha consulta aqui, e eu posso rodar essa mesma consulta aqui, tá bom?

**[02:28]** E claro que você pode rodar essa consulta também, por exemplo, através de Postman, através do seu URL. Quer ver? Vou copiar aqui. Copy a URL, vou abrir aqui o terminal. Vou copiar e colher aqui. Você vai ver, fiz a consultaa aqui e olha o retorno dela como esperado, data, categories e tudo mais tudo certinho, tá bom? então perceba que a gente simplesmente assim conseguiu fazer a nossa integração com o FastAPI expondo uma rota no nosso servidor FastAPI para falar com o nosso servidor GraphQL

---

← [Suporte ao Pydantic](../m11-trabalhando-com-graphql/f342-m11-a04-suporte-ao-pydantic.md) · [Testando a API GraphQL](../m11-trabalhando-com-graphql/f342-m11-a06-testando-a-api-graphql.md) →
