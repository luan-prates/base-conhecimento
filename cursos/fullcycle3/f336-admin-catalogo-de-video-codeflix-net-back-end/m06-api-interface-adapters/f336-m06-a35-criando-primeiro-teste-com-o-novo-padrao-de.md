---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "API - Interface Adapters"
aula: 35
titulo: "Criando primeiro teste com o novo padrão de response com data"
duracao: "05:49"
status: transcrita
conteudo_id: 8200
video_id: "c5cf1e0b-c5d0-49e7-b572-8385fedee682"
temas: []
---

# Criando primeiro teste com o novo padrão de response com data

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [API - Interface Adapters](f336-m06-api-interface-adapters.md)

← [Adaptando o endpoint list para usar snake case](../m06-api-interface-adapters/f336-m06-a34-adaptando-o-endpoint-list-para-usar-snake-case.md) · [Alterando o primeiro endpoint com a response com a propriedade data](../m06-api-interface-adapters/f336-m06-a36-alterando-o-primeiro-endpoint-com-a-response-com.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Sejam muito bem-vindos, muito bem-vindos a mais uma aula. Nessa aula aqui a gente vai dar prosseguimento aí, né, às nossas adaptações aí no contrato, pra retrocompatibilidade com a aplicação atual, como que já tá atualmente e com a API que era antes, né? Então, a gente seguindo aquela linha, eu vou até trazer aqui novamente o que a gente escreveu ali algumas aulas atrás, que é aqui, né? A gente transformou tudo aqui em um Snick Case, na verdade, deixa eu só transformar isso aqui também, né? Que era um dos pontos que a gente tinha que fazer, Snick Case. Bom, Snick Case tá feito. O segundo ponto era, a gente teria Deira, né, quando for objetos que somente vão trazer algum dado, e quando tem metadados envolvidos, a gente tem um Meira aqui também. Esse Meira é um objeto aqui onde vai ter os dados, né, de metadados, né?

**[00:50]** E aí, por exemplo, um GetPaginado aí é que vai ter as informações de paginação, né? Um Get sem ser paginado, ele ficaria assim, ele não seria um Array, traria um Deira, e dentro desse Deira, traria o objeto. Seria isso aqui. Ok? Então, é isso aí que a gente vai fazer nessa aula, a gente vai criar esse Deira aqui, beleza? Então, vamos lá. Bom, aqui, né, puxando, deixa eu pegar aqui os nossos testes, e vamos escolher um teste. Um exemplo aí, de carinha, que eu vou usar esse Meira, é o Get, né? Na verdade, todos vão usar, mas a gente vai começar pelo Get aí. Então, aqui nos testes da Next Range, eu vou vir aqui no Category, e eu tenho o GetCategory, ok?

**[01:35]** Esse GetCategory aqui, então... Ah, lembrando, caso de erro, a gente não precisa tratar com Meira ou Deira. Caso de erro, retorna o erro ali direto. Beleza? Esse é só pra caso de sucesso. Então, beleza. Aqui, o Get, né? GetCategory, aí eu espero que ele me retorne um id, retorne o name, retorne description, retorne isActive, etc. Porém, agora, a gente sabe que a gente vai ter um outro objeto, né? A gente vai ter um cara que vai retornar um Deira. Então, eu vou criar, por enquanto, um objeto aqui, vai ser um class, esse aqui é o Get, né? Então, GetCategoryResponse. Esse GetCategoryResponse, ele vai ter um Meira, e esse Meira, opa, Meira, na verdade, eu tô viajando aqui, vai ter um public Meira, que vai ser do tipo desse cara aqui, um CategoryModelOutput, ok?

**[02:36]** Um public CategoryModelOutput Meira. E esse Meira vai ter um GetSet. Na verdade, não vai ter set não, vai ter um Get só, tá bom. E beleza, é isso aqui que a gente vai receber de resposta. E o que eu precisaria fazer aqui, então, é, na hora que a gente der um Get nesse cara, em vez de eu receber um CategoryModelOutput, eu vou receber um CategoryResponse, ok? E aí, nesse CategoryResponse, ele vai vir aqui pro Output, o Output agora vai ser um pouquinho diferente, vai ser assim, Output.Meira, shouldNotBeNull também, ok?

**[03:21]** Aqui, o nosso Output. Opa, na verdade, eu pus Meira, mas não é Meira não, né? É Deira. E esse cara é Deira. Meira é só quando for os métodos da arvore, paginação, etc. Quando é o dado direto, que eu estou buscando, por exemplo, a categoria, aí é Deira. Beleza? Então, Deira. E aí, esse carinha aqui, né? ShouldBe... Ok. Aqui também eu vou verificar o ID, na verdade, do Deira. Aqui vai ser o Name do Deira, aqui vai ser a Description do Deira, aqui vai ser o Executive do Deira, e aqui vai ser o CreatedAss do Deira, ok? Aqui também é Deira. Output... Nossa, aqui eu acho que eu vacilei, né? Nesse carinha aqui. Esse carinha deveria comparar com o nosso ExempleCategory, na verdade, né?

**[04:10]** Nosso Output deveria ser igual ao nosso ExempleCategory aqui. Esse CreatedAss deveria ir pro Category, não comparei com ele mesmo, aí realmente não vai ter erro, né? Bom, perfeito até aqui. Ok, então, vamos lá. Aqui eu só vou avisar que esse cara vai vir, com certeza. Perfeito. Então, agora eu vou executar o teste e vamos ver o que vai acontecer. Foi no Get aqui, né, que eu acabei alterando. Eu vou alterar só um teste por enquanto, porque eu não quero que quebre todos, eu não vou alterar mais de um. Vou alterar só o suficiente para fazer um teste quebrar. Beleza? Que é a nossa 3D desde o 3D, né? Vamos lá...

**[05:00]** Opa, quebrou de fato. Se eu pego aqui, o que ele está reclamando? Poxa, ele esperava que o data não fosse nu e veio nu. Veio nu porque a API não está respondendo com esse cara, ela está respondendo de maneira diferente, ok? Então, bom, aí a gente vai partir para a implementação para a gente de fato ter esse data aí, perfeito? E vamos fazer isso na próxima aula, beleza? Por enquanto, nessa aula que a gente fez o teste, um teste, só de exemplo aí, o teste que quebrou, é o que a gente precisava. Na próxima aula a gente parte para o código de implementação para fazer a nossa API retornar de fato os itens dentro de um Deira, né? O item dentro de um Deira, quando for paginação retorna o Deira e o Mera, e a gente vai fazendo passo a passo aí, beleza? Espero que vocês tenham gostado, muito obrigado por estar comigo mais uma aula e até a próxima, hein?

**[05:47]** Abração, valeu!

---

← [Adaptando o endpoint list para usar snake case](../m06-api-interface-adapters/f336-m06-a34-adaptando-o-endpoint-list-para-usar-snake-case.md) · [Alterando o primeiro endpoint com a response com a propriedade data](../m06-api-interface-adapters/f336-m06-a36-alterando-o-primeiro-endpoint-com-a-response-com.md) →
