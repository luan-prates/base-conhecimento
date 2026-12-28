---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Infra CastMembers"
aula: 5
titulo: "Implementando o Get"
duracao: "02:52"
status: transcrita
conteudo_id: 8905
video_id: "789e4d37-fd4a-4cf1-8e53-30e71d24e70e"
temas: []
---

# Implementando o Get

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Infra CastMembers](f336-m13-infra-castmembers.md)

← [Teste do Get](../m13-infra-castmembers/f336-m13-a04-teste-do-get.md) · [Teste do Get gerando NotFound](../m13-infra-castmembers/f336-m13-a06-teste-do-get-gerando-notfound.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo a mais uma aula. E nessa aula aqui a gente vai dar para o segmento, o nosso GET. Agora a gente vai implementar esse cara. Então vamos lá no repositório. Aqui no search, em entrada, né? Repositories. E a gente tem aqui o nosso Cache Member Repository. Então bom, para implementar o GET desse cara, vamos procurar ele aqui, a gente tem o GET aqui. Bom, vou deixar ele aqui, eu não vou mudar ele de lugar não. Vamos só implementá-lo. Então, aqui o GET recebeu um ID e um Cancellation Token, né? Então o que eu vou precisar fazer vai ser o seguinte. Eu posso até dar um return aqui. E nesse cara, eu vou lá no meu Cache Member, né? Dou um ponto, As No Tracking, para ele já tirar o Tracking do Entity Framer.

**[00:47]** Bom, com o As No Tracking, então, eu posso dar um First, First, Orderful Async. E o que eu faço nesse First, Orderful Async? Primeiro eu busco, né? Faço aqui um x, x.id, que é a nossa Carry, né? Eu vou pegar um item do banco e ver se o x.id bate com o x.id que eu tenho aqui. Belezinha. E aqui eu faço também o Cancellation Token, né? Eu passo o Cancellation Token aí, que como esse é um método Async, ele vai precisar. Então, beleza. Aqui, como ele é Async, então eu dou um Arrange, tá bem. Ah, na verdade aqui tem que ser Async, né? Então eu dou o Arrange, então. Então, belezinha. E está a versão aqui falando, né? Mas aí eu mando a referência de possível NULL, né?

**[01:43]** Mas, por enquanto, a gente não precisa verificar, porque vai ser algo que a gente vai implementar aí nos próximos dias. Porque quando é NULL, a gente tem que dar uma Exception. Então nos próximos testes a gente vai verificar isso. Beleza? Nesse caso aqui, como eu vou retornar uma Promise aqui, talvez eu nem precise desse cara, né? Eu posso fazer assim. Então ele já consegue retornar. Ok? Vamos ver se o Get vai passar, se o Get atual já passa com isso que a gente fez aqui. Vamos lá. Já está sob a memória. Vai rodar. E está lá, passou. Realmente ele conseguiu inserir, né? Ele fez a inserção antes.

**[02:28]** E depois ele fez um Get ali e realmente conseguiu trazer esse item e trouxe certinho. E bom, nessa aula era isso que a gente queria verificar. Na próxima aula a gente vai verificar também a questão do NULL. Pois, se retornar NULL, o que eu faço, né? A gente já tem aquela regrinha, aquela decisão arquitetural que a gente fez, que é retornou NULL, o próprio repositório vai soltar uma Exception para cima. Beleza? Então na próxima aula a gente vai implementar isso. Bom, nessa aula que era isso. Espero que você tenha gostado e até a próxima aula. Valeu!

---

← [Teste do Get](../m13-infra-castmembers/f336-m13-a04-teste-do-get.md) · [Teste do Get gerando NotFound](../m13-infra-castmembers/f336-m13-a06-teste-do-get-gerando-notfound.md) →
