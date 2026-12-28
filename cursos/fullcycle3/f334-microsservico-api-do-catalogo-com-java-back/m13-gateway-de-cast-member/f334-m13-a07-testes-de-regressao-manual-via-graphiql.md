---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Gateway de cast member"
aula: 7
titulo: "Testes de regressão manual via graphiql"
duracao: "04:57"
status: transcrita
conteudo_id: 12436
video_id: "a3d79549-aa08-46d5-90f3-cd2fcc1c5ae9"
temas: []
---

# Testes de regressão manual via graphiql

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Gateway de cast member](f334-m13-gateway-de-cast-member.md)

← [TDD e implementação do método findall do gateway de cast member](../m13-gateway-de-cast-member/f334-m13-a06-tdd-e-implementacao-do-metodo-findall-do-gateway.md) · [Criando o kafka listener de cast member](../m14-kafka-listener-do-cdc-de-cast-member/f334-m14-a01-criando-o-kafka-listener-de-cast-member.md) →

## Transcrição

**[00:00]** Bom, coloquei para executar aqui o meu Elasticsearch, vamos rodar a aplicação aqui. Bom, olha lá, aparentemente funcionou, ele não vai achar o Kafka porque realmente o Kafka não está de pé. Deixa eu trazer então aqui, oh, cadê? Trazer uma ab aba nova aqui. Localhost. Graphic. E... Opa, pera aí. Será que por causa da falta do Kafka... Ele não subiu? Ah, é por causa da falta do Kafka ele não subiu. Então não tem problema. A gente sobe aqui também. Subir. vamos dar play vamos dar playzinho neles bom acho que subiu, vamos executar de novo a aplicação vamos subir agora com o Elastic e com o Kafka, né? Pra subir completa.

**[01:06]** Beleza. Opa, agora foi, hein? Ou não? Pera aí. Ele deu algum problema. Ah, tá bom. Ele deu um problema pra se conectar aqui com a aplicação remota, então vou ter que dar play em tudo aqui, não vai ter jeito. Vou ter que dar play em tudo só para eu poder fazer um testezinho de uma coisa. era conseguir fazer... Ah, nem precisava da aplicação remota, precisava do KeyClone, na verdade. É, o problema era o KeyClone.

**[01:55]** Eu confundi. Mas o importante era separar essas coisas pro profile. Não, eu quero subir só o profile de crude, onde você só dá o search, quero subir o profile com replicação. Assim você garante que consegue subir a aplicação com menos dependências, porque no dia a dia do desenvolvimento é ruim ter tanta dependência assim, porque você tem que subir, tem que dar uma tampa à rua, enfim, agora funcionou ali. Deixa eu executar aqui de novo então. Então a gente está falando que se a gente fizer uma query aqui por guest members sem fazer filtro algum buscando id e name, retornou vazio porque claro a gente não tem, Então eu vou comentar tudo isso aqui e vou criar uma mutation, create cast, casting e aí eu vou chamar aqui o saveCastMember até tem umas variáveis aqui que dá pra usar, né?

**[03:12]** saveCastMember member passando de input 1, cast member, ixi já me esqueci, a gente consegue, já me esqueci como é que faz aqui dessa forma, então peraí vamos usar o do builder aqui, mutation, antes de usar uma mutation nova save cast member, pegar da variável, da variável da variável, da variável, da variável da variável, beleza, então a gente já tem aqui o nosso save cast member e de retorno a gente quer o id e a gente quer o name também salvei vou mudar o id pra 456 e vou salvar o gabriel salvei e agora vou mudar o id pra 789 e vou salvar como director o leonan salvei.

**[04:05]** Se eu voltar lá de novo, deletar isso aqui, query, guestMembers, id, name, type, created edge, updated edge. Boom, tem os três, hein? Salvos lá no nosso Elasticsearch. Então se a gente for até o Elasticsearch e eu não lembro qual versão que tá, acho que é essa. Search Light, vou usar a busca simples, buscar por Cast Members e... Tum, olha lá, charge zoom, retornou o cast member. Wesley, Gabriel e Leonan. Então, está tudo persistido, bonito, no nosso Elasticsearch.

**[04:54]** Vejo vocês na próxima aula.

---

← [TDD e implementação do método findall do gateway de cast member](../m13-gateway-de-cast-member/f334-m13-a06-tdd-e-implementacao-do-metodo-findall-do-gateway.md) · [Criando o kafka listener de cast member](../m14-kafka-listener-do-cdc-de-cast-member/f334-m14-a01-criando-o-kafka-listener-de-cast-member.md) →
