---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Use Cases CastMembers"
aula: 10
titulo: "Implementando o DeleteCastMember"
duracao: "08:24"
status: transcrita
conteudo_id: 8863
video_id: "c97ccd96-0568-410d-822f-e9d17e9f6aae"
temas: []
---

# Implementando o DeleteCastMember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Use Cases CastMembers](f336-m12-use-cases-castmembers.md)

← [Teste do DeleteCastMember](../m12-use-cases-castmembers/f336-m12-a09-teste-do-deletecastmember.md) · [Testando o caso de NotFound do DeleteCastMember](../m12-use-cases-castmembers/f336-m12-a11-testando-o-caso-de-notfound-do-deletecastmember.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. E nessa aula aqui a gente vai partir, então, pra implementar o nosso DeleteCacheMember, o nosso UseCase de DeleteCacheMember que a gente já testou, porém o teste não está passando porque a gente ainda não tem ele implementado. Então vamos lá! Eu vou primeiro aqui no nosso Application, UseCase, a gente tem aqui o CacheMember e já temos aí o Create e o Get e a gente vai criar a pastinha do Delete. DeleteCacheMember. Ok, DeleteCacheMember. Então nesse cara eu vou criar dois carinhas novos. O primeiro carinha novo vai ser um DeleteCacheMemberInput. DeleteCacheMemberInput, ok.

**[00:50]** Esse carinha aqui vai ser public, a gente remove esses carinhas daqui. E aqui então, a gente vai falar que esse carinha, ele vem do eRequest, né? eRequest. Só que dessa vez ele não tem nada, porque ele não vai precisar ter nada no generic dele. E aqui ele vai ter uma propriedade que vai ser o id, que vai ser um did, um id. Ok, e é isso então. E aí a gente faz um construtor para facilitar a nossa vida e para trabalhar com ele. A gente só transforma esse construtor aqui para um expression e passa ele para baixo. Beleza? Até aqui tudo certo então? Nosso input está aí, está feito. DeleteCacheMemberInput.

**[01:36]** Vamos lá para o nosso interface, né? Vamos criar aqui a interface então. Interface. Vai ser o eDeleteCacheMember, que é a interface do interface. Belezinha. Aqui vai ser então public esse cara. Eu vou remover esse cara daqui. E aqui no DeleteCacheMemberInterface, a gente vai falar que ele é um eRequestHandler. eRequestHandler. Este eRequestHandler vai receber o nosso input, que vai ser o DeleteCacheMemberInput. Ok? Então a gente passa aqui. Vamos medir isso. Belezinha.

**[02:24]** DeleteCacheMember, eRequestHandler, DeleteCacheMemberInput. Bom, até aqui tudo bem então? O que a gente precisa aqui vai ser então... Na verdade aqui a gente não vai precisar. A gente vai precisar implementar só a nossa classe concreta. Então eu deixo aqui. E realmente eu posso só passar aqui somente o que ele vai receber, quando eu não preciso ter output. E aqui está belezinha então. Então o que eu farei, eu vou vir lá na nossa pastinha e agora eu vou criar de fato a nossa implementação concreta desse useCase, que vai ser a nossa... DeleteCacheMember. Isso, DeleteCacheMember.

**[03:09]** Ela vai ser public. Public. Posso remover essa galera aqui de cima. Este cara aqui, ele vai ser uma implementação da nossa eDeleteCacheMember. Ok. Opa, isso. Isso vai ser a interface. Belezinha. Essa daqui é a interface então. Ele vai receber um input, que é o DeleteCacheMemberInput e um cancellation token. Ok. E a gente vai ter aqui dois caras. Um private readonly, que vai ser o nosso eCacheMemberRepository. Que vai ser o nosso repository. E a gente também vai ter um outro cara.

**[03:57]** Opa, deixa eu trazer ele. Também vai ser um private readonly. Deixa eu colocar aqui. Private. Private readonly e unit of work. Vai ser aqui um unit of work. Ok. E esse cara eu vou trazer ele aqui. Perfeito. Então, aqui na execução, a primeira coisa que eu vou fazer vai ser ver se realmente eu tenho na minha persistência, este CacheMember que está sendo apagado. Então var CacheMember igual a repository.get E aí aqui eu passo o id do CacheMember, que vai ser o nosso request.id Request.id E também passo um cancellation token, que vai ser o cancellation token que eu recebi aqui em cima.

**[05:00]** Cancellation token. Beleza. Nossa, na verdade ficou bem esquisito isso aqui, né? Belezinha, recebi. Aqui eu não preciso me preocupar em tratar, porque o get, até que a gente está usando a regra aí, que o get sempre vai retornar o item. Se não tiver o item, ele vai saltar exception. Então ok, a gente já deixa por conta dele essa exception aí. Então, o que mais que a gente vai precisar aqui? CacheMember, ok. Então a gente agora vai precisar mandar um delete, né? Repository, na verdade aqui também é um await, e aí a gente já coloca um async aqui. Async. Então aqui é um repository.delete E aí nesse delete eu vou passar o nosso, na verdade o nosso CacheMember que a gente acabou de receber e também o nosso cancellation token que a gente tem ali. Beleza.

**[05:54]** Bom, feito isso, também precisa dar o await aqui. Bom, ok, então eu recebi, busquei, deu certo, deletei, não deu nenhum erro até aqui. Bom, se não deu nenhum erro até aqui, o que eu preciso fazer aqui vai ser só comitar a minha transação aí então. Vai ser o unitoffwork.commit E aí eu comito passando o cancellation token aqui. Beleza. Nossa, de novo ele pegou esse console e cancel argument. Beleza. E aqui, por mais que eu não passei nenhum tipo de retorno, o próprio mediator sempre pede para retornar um unit, né? Então eu dou aqui um return unit.value Que é só um retorno para ele, um retorno de pool só para ele saber que é um retorno.

**[06:47]** Mas esse retorno ele não, acaba não se traduzindo em nada lá para o componente cliente desse use case, dessa classe. Beleza. Bom, em tese a implementação é essa, vamos ver aí se o nosso teste consegue passar agora, se consegue rodar bonitinho ele passar. Opa, houve algum erro. Vamos ver, o que houve de erro. Delete cache member do node que contém o constructor. Ah, verdade, verdade. Eu coloquei para injetar aqui por dependência, mas eu não queria o constructor que injeta por dependência esses caras. Então vamos lá. Constructor. Ok. E aí, boa. Então agora eu vou receber esses dois carinhas aqui no constructor. E injeto eles.

**[07:35]** Perfeito. Agora sim vai passar. Real. Acabei que... É, por isso que é bom também receber os testes aí antes. Mas boa, vamos lá. E passou. Beleza. O que a gente esperava que acontecesse está acontecendo. Então o comportamento esperado está sendo executado aí. Perfeito. Então terminamos aí o nosso teste. Na próxima aula a gente parte para fazer o teste daquela exception not found. Só para a gente garantir que também um not found aqui vai chegar para o componente cliente desse use case, dessa classe aqui, vai chegar também lá a exception certinha, que ela não vai parar no meio do caminho. Beleza? Então por essa aula é isso.

**[08:20]** Espero você na próxima aula e até lá. Abração. Valeu.

---

← [Teste do DeleteCastMember](../m12-use-cases-castmembers/f336-m12-a09-teste-do-deletecastmember.md) · [Testando o caso de NotFound do DeleteCastMember](../m12-use-cases-castmembers/f336-m12-a11-testando-o-caso-de-notfound-do-deletecastmember.md) →
