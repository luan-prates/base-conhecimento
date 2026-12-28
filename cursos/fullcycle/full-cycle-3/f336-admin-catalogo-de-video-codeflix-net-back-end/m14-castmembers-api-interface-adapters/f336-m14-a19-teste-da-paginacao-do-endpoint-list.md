---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "CastMembers API - Interface Adapters"
aula: 19
titulo: "Teste da paginação do endpoint list"
duracao: "04:48"
status: transcrita
conteudo_id: 9179
video_id: "d3b1279c-36fb-4718-b96e-9e91e26abde8"
temas: []
---

# Teste da paginação do endpoint list

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [CastMembers API - Interface Adapters](f336-m14-castmembers-api-interface-adapters.md)

← [Testando a lista vazia no endpoint de List](../m14-castmembers-api-interface-adapters/f336-m14-a18-testando-a-lista-vazia-no-endpoint-de-list.md) · [Ajustando o endpoint de listagem para a paginação](../m14-castmembers-api-interface-adapters/f336-m14-a20-ajustando-o-endpoint-de-listagem-para-a-paginacao.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nessa aula aqui, a gente vai dar para o segmento, né? E a gente vai testar a listagem, testar a paginação da listagem, beleza? Bom, a princípio, o que a gente vai fazer? Vou duplicar esse cara aqui. Criar um novo teste com ele mesmo. Aqui, beleza. E aqui, eu vou colocar... Paginated. Testar paginado, né? Paginated, beleza. E, bom, aqui vai seguir igual. Agora, vamos lá no nosso teste de integração, para a gente pegar uma base ali para essa paginação. Vou vir aqui no Base. Opa! Na verdade, no Application. Use Cases. Cast Member.

**[00:47]** E List Cast Members, beleza? Aqui no List Cast Members que a gente fez lá no teste de integração, a gente tinha que ter a paginação também. Esse carinha aqui, ok? Então, vou pegar esses Inlines aqui. Vou pegar esse carinha aqui também. Beleza. Então, vamos lá voltar no nosso List Cast Members API Test. Ok? Esse carinha aqui é o que eu dupliquei. Então, o que eu farei? Vou colocar aqui aqueles parâmetros do Inline, beleza? E aqui, agora, eu vou receber também parâmetros, né? Esses parâmetros aqui. Belezinha até aqui. Então, agora vai ser um Theory. Theory, né? Theory. Ok.

**[01:33]** Um Theory, né? E bom, aqui, então, paginado. Ok, quantidade para gerar. Então, eu vou vir aqui e quantidade para gerar vai ser gerada anomicamente, né? A página, agora eu tenho Page e Per Page. O que eu farei? Aqui, em vez de mandar só o Get, eu vou mandar o Get, vírgula, e os parâmetros, né? Vai ser um new, vai ser ListCastMembers. New ListCastMembers. Ok. Eita, era para ser assim, não. Apagar aqui. New ListCastMembers. Ok. Missing File. Agora, ListCastMembers Input, né? Por isso que está venceu.

**[02:18]** ListCastMembers Input. Aqui, ListCastMembers Input. Ok. E eu vou passar somente dois carinhas para ele. Na verdade, quando eu passo alguns, eu tenho que passar todos. Então, eu vou passar por aqui. Que vai ser o nosso... Nosso Page. Igual a um. Na verdade, o que veio aqui, nosso Page. Nosso Page vai ser igual a Page. E o nosso Per Page vai ser igual ao que veio no nosso ListCastMembers Input. Igual ao que veio no Per Page. No Per Page. Beleza. Ok. Bom. Certinho esse cara aqui. Page igual a Page. Per Page igual ao que veio no Per Page. E aí eu tenho que verificar. Expected Quantity Items.

**[03:04]** A quantidade de itens que veio. Na verdade, o total acaba que vai continuar batendo, né? Certinho aqui. Mas o Expected Quantity Items que tem que verificar se o que veio, né? E esse aqui é realmente o que veio. Have Count. Tem que verificar se o que veio tá batendo. Beleza. Então, em tese é isso esse teste. Vou rodar aqui o Test Explorer, só pra gente ver. Test Explorer. Venho aqui no Paginated. E vamos rodar esse cara pra ver se vai bater, se vai dar certo. Vamos lá. Vai gerar 10 itens. E aí vai na página 1. Vai colocar Per Page de 5. Ou seja, tem que gerar... Tem que atornar 5 itens. Não é o total de 10, mas é atornar 5 itens. Vamos ver se é isso que tá acontecendo mesmo.

**[03:49]** Que, na verdade, né? A gente já sabe que não vai ser. Porque a gente ainda não fomos ali no Endpoint pra fazer ele realmente paginar. Ele só tá pegando e criando o Input. Mas vamos ver. Ah, deu ruim, deu ruim. Deu ruim e deu ruim. Ele vai reclamar provavelmente das quantidades, né? Poxa, esperava 5 e veio 10. Aqui, esperava 5 e veio 10. Aqui, por exemplo, esperava 2, eu acho. Esperava 2 e veio 7. Ou seja, né? Bom, todos aqui estão implementando tudo. Beleza? Bom, nessa aula aqui, eu vou fazer uma aula teste e uma aula implementação pra ficar mais fácil também de buscas futuras e etc. Beleza? Então, aqui a gente testou essa questão aí de retornar a paginação certinha.

**[04:35]** Na próxima aula, a gente parte pra alterar o nosso teste ali, né? Perdão, alterar o nosso Endpoint pra de fato ele filtrar desse jeitinho. Beleza? Bom, obrigadão pela presença. Até a próxima aula. Valeu, hein? Abraço.

---

← [Testando a lista vazia no endpoint de List](../m14-castmembers-api-interface-adapters/f336-m14-a18-testando-a-lista-vazia-no-endpoint-de-list.md) · [Ajustando o endpoint de listagem para a paginação](../m14-castmembers-api-interface-adapters/f336-m14-a20-ajustando-o-endpoint-de-listagem-para-a-paginacao.md) →
