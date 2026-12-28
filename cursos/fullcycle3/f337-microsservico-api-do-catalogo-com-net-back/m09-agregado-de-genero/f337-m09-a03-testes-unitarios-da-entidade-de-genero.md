---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Agregado de Gênero"
aula: 3
titulo: "Testes unitários da entidade de Gênero"
duracao: "04:20"
status: transcrita
conteudo_id: 12008
video_id: "178685e8-5bbc-4d30-9d22-1d87b8e0d214"
temas: []
---

# Testes unitários da entidade de Gênero

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Agregado de Gênero](f337-m09-agregado-de-genero.md)

← [Fixture para testes unitários da entidade de Gênero](../m09-agregado-de-genero/f337-m09-a02-fixture-para-testes-unitarios-da-entidade-de.md) · [Criação da entidade Gênero](../m09-agregado-de-genero/f337-m09-a04-criacao-da-entidade-genero.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso, e na aula de hoje nós iremos criar a classe de testes unitários para entidade gênero. Será uma classe bem simples, nós teremos simplesmente quatro cenários, o primeiro dos cenários é para o caso em que nós informamos todas as propriedades e todas as propriedades são válidas, nós teremos um segundo cenário onde a lista de categorias enviada para o construtor é nula, ou seja, o nosso construtor ele precisa validar se essa lista é nula, e caso seja nula ele simplesmente cria uma lista vazia de categorias, beleza? Nós teremos também um cenário de erro, onde o id informado é inválido, e um segundo cenário de erro onde o nome informado é inválido, tá? Então vamos lá, vamos criar a nossa classe, nós já criamos várias classes de testes dessa forma, então nós teremos aqui genuitest, nós vamos aqui simplesmente referenciar a collection, vou colocar nameof e o nome da fixture. Dessa forma nós conseguimos obter uma instância dessa fixture através do nosso construtor. Eu vou copiar a definição do nosso teste de sucesso, tá? O teste em que todas as propriedades são informadas, né?

**[01:10]** Todos os argumentos são informados, para isso nós obtemos um gênero válido a partir da nossa fixture, e em seguida nós criamos uma instância de gênero passando cada uma das propriedades criadas pela nossa fixture. Logo em seguida nós simplesmente validamos se cada uma das propriedades tem o valor corretamente atribuído, tá? Para categorias nós utilizamos o BeEquivalentTo, que verifica cada um dos itens dentro dessa lista, e verifica se as propriedades de cada um desses itens equivalem às propriedades da nossa outra lista, tá? Beleza, nós temos aqui toda uma parte da namespace do gênero, para que a gente não tenha nenhum conflito, uma vez que nós estamos aqui numa namespace que também se chama GERMY, porém dentro do projeto de testes unitários. Beleza, esse aqui é o primeiro cenário, o mais simples. Nós teremos um outro cenário muito semelhante a esse, porém agora nós não vamos informar essa lista de categorias, nós vamos passar essa lista aqui como um valor nulo, e nós precisamos verificar que categorias agora deve ser vazia, essa lista deve ser vazia, BeEmpty, ok?

**[02:24]** Vamos só ajustar o nome, o nome desse método pra WhenCategoriesIsNull, e é isso aí, tudo pronto, tudo certo, agora vamos para os casos de erro, tá? Deixa eu copiar aqui esse cenário. Temos aqui o caso em que o id é inválido, nós obtemos novamente uma instância válida de gênero, nós definimos uma action aqui porque nós esperamos que a instanciação desse gênero lance uma exceção, tá? É por isso que nós não instanciamos diretamente, porque nós precisamos capturar essa exceção, e o que nós informamos aqui é um id empty, um id vazio, um guide empty, e nesse caso nós esperamos que a nossa action, ela lance uma exceção do tipo EntityValidationException, inclusive nós já temos esse cara, deixa eu importar, ótimo, deixa eu ver aqui se nós já conseguimos importar o fluent, não acho que vai dar um erro, depois nós ajustamos quando nós criarmos a nossa entidade, e quando ele lançar essa exceção, a mensagem deve ser id should not be empty or null. Ótimo, nós teremos agora um último cenário de teste em que o nome é inválido, então nós vamos colocar o id EmbeddedName, nós teremos aqui agora um exemplo id, porque o id é válido, e para nome nós teremos aqui null.

**[03:48]** E o que nós esperamos agora é uma mensagem diferente, né, uma mensagem que é informado que o nome não pode ser vazio ou nulo, porém o tipo da exceção é exatamente a mesma, EntityValidationException. Beleza, esses daqui são os quatro cenários de teste que nós teremos para a nossa entidade, você pode observar que nós passamos de uma forma mais rápida por eles, porque esses cenários são bem simples e nós já fizemos vários desses cenários aqui, muito parecidos com esses, inclusive lá no Agilmento Catálogo de Vídeos. Eu espero que você tenha gostado, nós nos vemos na nossa próxima aula.

---

← [Fixture para testes unitários da entidade de Gênero](../m09-agregado-de-genero/f337-m09-a02-fixture-para-testes-unitarios-da-entidade-de.md) · [Criação da entidade Gênero](../m09-agregado-de-genero/f337-m09-a04-criacao-da-entidade-genero.md) →
