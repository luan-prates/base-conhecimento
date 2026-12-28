---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Python ( Back-end )"
modulo: "Introdução"
aula: 3
titulo: "API listagem de vídeos"
duracao: "04:33"
status: transcrita
conteudo_id: 14928
video_id: "0acdcc35-806e-431f-a4af-a9812f881ef2"
temas: []
---

# API listagem de vídeos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Python ( Back-end )](../f342-microsservico-api-do-catalogo-com-python.md) › [Introdução](f342-m01-introducao.md)

← [Diagrama C4](../m01-introducao/f342-m01-a02-diagrama-c4.md) · [Criando o nosso banco MySQL](../m02-configurando-kafka-e-banco-de-dados/f342-m02-a01-criando-o-nosso-banco-mysql.md) →

## Transcrição

**[00:00]** E aí pessoal, aqui eu estou só com um breve exemplo de como vai ser uma das nossas APIs, ou melhor, um dos nossos endpoints, no caso para listar catégories. Eu não sei se está muito pequeno aí a fonte, porque infelizmente o Chrome não dá zoom nessa parte aqui de cima, mas basicamente aqui eu estou em localhost 8000 barra catégories. E aí você vai ver que a gente tem um contrato parecido com a listagem que a gente fez lá na administração do catálogo. Tá bom? Mas aqui tem um pouco mais de opções de listagem, de busca, de paginação. E olha só, por exemplo, a gente vai ter o data, onde vai estar listando as categorias. Certo? Então você vê que os atributos são... Eu acredito que são todos os mesmos. Se eu não mudei nada, a ideia é que sejam todos iguaizinhos ao que a gente Então, tem o ID, tem quando foi criado, o citativo se não está, o nome, a descrição, enfim.

**[00:45]** Aqui, então, a gente tem a listagem das categorias. E aqui embaixo, a gente tem o meta, que vai ser justamente dizendo em qual página a gente está, quantos elementos eu mostro por página, qual atributo, ou melhor, por qual atributo que eu estou ordenando, o sort de ordenação, e qual a direção de ordenação, e qual é a direção Dessa ordenação, se é ascendente ou descendente Ou seja, em ordem crescente ou decrescente E olha que legal, agora Você vai perceber que a gente pode fazer coisas como Por exemplo, aqui, perPage igual a 1 Significa que eu vou mostrar apenas Um elemento aqui por página, tá bom? E aqui embaixo, inclusive, tá mostrando também pra mim Olha, eu tô na página 1 e tem um elemento Por elemento por página. Então você pode perceber que aqui a gente está vendo o movie. E aí se eu, por exemplo, trocar aqui per page igual a 1 e page igual a 2, você vai perceber que eu estou mostrando o segundo item, que é o series.

**[01:31]** Então, mais uma vez, ordem de nome crescente, o movie vem antes do series, ou seja, a M vem antes do S. E aí se a gente mudar, por exemplo, aqui para indirection igual e Direction igual a D-E-S-C de descendente. Então a gente vai dar um Enter aqui e você vai perceber que agora eu estou mostrando o Move na segunda página, ou seja, se eu tirar, vamos botar o PorPage igual a 2 de novo, aí eu não posso estar na página 2, tem que estar na página 1. Olha só, agora você vai ver que S está vindo antes do M. Por quê? Porque agora a direção da minha ordenação está descendente. Tranquilo? E o mais legal é que eu posso também colocar uma busca aqui. Por exemplo, search igual. E eu vou buscar, por exemplo, por series. E aí você vai perceber que o único elemento que aparece aqui é esse. Tá bom? Series.

**[02:17]** E, inclusive, nesse caso, a gente vai ver como configurar isso. Tá bom? Quais campos estão sendo procurados. Nesse caso a gente está procurando tanto por name ou valores em description, tá bom? E o Elasticsearch é muito bom para isso, ele é muito performático para esse tipo de busca, digamos assim, de texto livre. Então aqui eu posso colocar, por exemplo, search igual a tv e você vai ver que também aparece esse elemento aqui, tá bom? Porque ele tem o tv aqui. Se eu botar search igual a alguma coisa aleatória, você vai ver que não retorna nada. E só para deixar claro, vamos tirar tudo e deixar só o search? Só para ficar um pouco mais simples, olha, não tem nada aqui. Eu vou botar, por exemplo, por category. E aí vai vir os dois elementos novamente. Por quê? Porque os dois têm category aqui na descrição deles, tá bom? Então essa vai ser a API que a gente vai implementar. Vai ser bem legal utilizar o FastAPI vocês vão ver como é fácil fazer esse tipo de API, o FastAPI utilizando o PyDentic também para definição dos modelos porque já vem com algumas validações automáticas que a gente não vai ter que ficar se preocupando em implementar validações, mais uma vez lembrando vai ser um projeto com muita pouca lógica de negócio, ele está muito mais voltado para como a gente consegue encaixar esses componentes configurar esses componentes de uma maneira que faça sentido e expor aqui. Mais uma vez, não é um curso de FastAPI, mas é claro que você vai acabar aprendendo um pouquinho sobre FastAPI, sobre como retornar esse tipo de resposta aqui, utilizando o PyDentic e tudo mais. E eu acho que vai ser bem maneiro. Ah, e mais uma coisa só para deixar claro, que aqui eu estou só listando categorias. A gente vai ter também de gêneros, por exemplo, e, claro, também dos vídeos, que são aquelas entidades um pouco maiores. Mas a gente vai ver justamente que, quando for um desses, por exemplo, um gênero que tem categorias associadas, a gente vai ter aqui um array, por exemplo, com os IDs das categorias associadas àquele gênero.

**[03:54]** A gente vai ver isso mais pra frente, tá bom? Mas o importante, eu queria só mostrar pra vocês, porque no fim das contas daquele nosso diagrama SE4, você percebeu aqui o nosso fluxo, né? Então, foi registrado no banco de dados aqui na direita, veio aqui pro, opa, desculpa, aqui embaixo, no database admin, foi sincronizado no Elasticsearch e, por fim, a gente tem essa API aqui, ó, HTTP, falando com o nosso database, que é o Elasticsearch. Tranquilo? E é aqui que a gente tá agora, quando eu mostro essa página, é exatamente nessa requisição que eu estou fazendo para aquele componente ali. E com isso a gente encerra esse módulo de introdução e no próximo módulo a gente vai finalmente colocar a mão na massa e espero vocês lá.

---

← [Diagrama C4](../m01-introducao/f342-m01-a02-diagrama-c4.md) · [Criando o nosso banco MySQL](../m02-configurando-kafka-e-banco-de-dados/f342-m02-a01-criando-o-nosso-banco-mysql.md) →
