---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "API GraphQL de genre"
aula: 5
titulo: "Implementando a mutation de salvar genre"
duracao: "05:30"
status: transcrita
conteudo_id: 12634
video_id: "5e689b02-44a0-40cb-9ca2-7b8c8d51d5a4"
temas: []
---

# Implementando a mutation de salvar genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [API GraphQL de genre](f334-m16-api-graphql-de-genre.md)

← [Testes integrados da mutation de salvar genre](../m16-api-graphql-de-genre/f334-m16-a04-testes-integrados-da-mutation-de-salvar-genre.md) · [Testes de regressão manual via graphiql e correção do nullable deletedAt](../m16-api-graphql-de-genre/f334-m16-a06-testes-de-regressao-manual-via-graphiql-e.md) →

## Transcrição

**[00:00]** Bom, então retomando aqui, a gente fez o teste, agora a gente precisa implementar a nossa mutation. Então vamos lá no controller, deixa eu subir aqui e acessar o controller por aqui que vai ser mais prático. List não, save Genera, use case Output, save Genera E aí é um mutation mapping E ele vai receber Vai receber Uma model que a gente vai criar Aqui agora Para cast member, vamos até copiar do cast member Só para agilizar Então aqui ó, Genera Package Models do Cast Member só pra agilizar. Então aqui ó, genre, package, models, vou colar aqui, vou chamar de genre DTO. Isso aqui não vai precisar. ID name, aqui é active, boolean, como vai vir de request, se passar nulo pelo menos não vai quebrar general dto, created as, set de string,endo, estamos usando esse cara

**[01:55]** no próprio ObjectMap customizado, então não vai fazer diferença pra gente. E até bom nem colocar ali, porque não limita o uso do pojo. argument, generalDto, input, vamos trazer o, diz .saveGeneralUserCase, execute new input, renovar input igual a isso aqui é...

**[02:52]** vou colocar como arg aqui arg.id, arg.name, arg.type arg.name, arg.type arg.name, arg.type arg.active active active arg.categories created at deleted at beleza return é isso aí então vamos fechar todos os outros aqui até podemos pôr um breakpoint aqui e vamos executar o nosso teste de criar genre inclusive eu esqueci de tirar isso aqui tudo pronto mais alguma coisa para ele no ponte a edipo ardi ismo não fez o banho a acho que tem que ser o mesmo cara, então pera aí, faz o seguinte, não tem problema save não gostei muito de como ficou, vamos só mudar o nome aqui mesmo então, use case input e aí esse argumento é esse, eu acho que aqui também tem deixa eu ver assim, ah tem name então é isso mas é o seguinte, não tem problema, vamos deixar esse assim e esse

**[04:32]** é do name input beleza arg veio tudo só não veio certo isso aqui então pera aí vamos ter que corrigir até deu pau ali então vamos lá vamos corrigir se passar direto vamos ver se dá certo vamos ver se dá certo bom beleza era só passar direto então deu certo então é isso né estamos com o nosso create savegen na verdade, a mutation também funcionando

---

← [Testes integrados da mutation de salvar genre](../m16-api-graphql-de-genre/f334-m16-a04-testes-integrados-da-mutation-de-salvar-genre.md) · [Testes de regressão manual via graphiql e correção do nullable deletedAt](../m16-api-graphql-de-genre/f334-m16-a06-testes-de-regressao-manual-via-graphiql-e.md) →
