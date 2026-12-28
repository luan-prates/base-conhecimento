---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Python ( Back-end )"
modulo: "Trabalhando com GraphQL"
aula: 4
titulo: "Suporte ao Pydantic"
duracao: "04:40"
status: transcrita
conteudo_id: 15044
video_id: "bdb488c3-8a0a-43c8-bed7-bad8a95e0be7"
temas: []
---

# Suporte ao Pydantic

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Python ( Back-end )](../f342-microsservico-api-do-catalogo-com-python.md) › [Trabalhando com GraphQL](f342-m11-trabalhando-com-graphql.md)

← [Passando argumentos para a API](../m11-trabalhando-com-graphql/f342-m11-a03-passando-argumentos-para-a-api.md) · [Integrando com FastAPI](../m11-trabalhando-com-graphql/f342-m11-a05-integrando-com-fastapi.md) →

## Transcrição

**[00:00]** A gente está aqui definindo os nossos tipos, digamos entre aspas, manualmente, porque toda vez eu estou definindo o id e o uid, o name, a description e tudo mais. Talvez você perceba que tem algumas coisas que estão repetidas, porque no fim das contas essa categoria é um subconjunto, expondo alguns dos atributos da nossa categoria à entidade. E o legal é que o Strawberry tem sim suporte ao Fast API, desculpa, ao PyDantic. Então, aqui na documentação deles, apesar de ser meio experimental, ele funcionou muito bem para alguns casos que eu testei, tá bom? Só para a parte de tipo genérico não funcionou como esperado, mas ele poupa bastante tempo nosso. Olha que bacana a sintaxe aqui. A gente pode simplesmente passar um modelo, por exemplo aqui, user, e aqui o user é uma classe do pidentic, e aí a gente pode dizer quais atributos a gente quer expor e colocar só o strawberry.auto que ele vai automaticamente definir o tipo desse atributo como o tipo que está definido no modelo no qual a gente está se baseando ou se a gente quiser expor todos os campos o que tem que tomar cuidado, que normalmente não é recomendado em APIs, você expor todos os campos assim, porque pode ser que alguém não intencionalmente altere a sua entidade e esse campo não deveria ser exposto para a nossa API e aí como a entidade for alterada esse campo acaba sendo exposto automaticamente, sem você às vezes querer então dá para usar sim, mas use com cautela esse all fields igual a true então vamos aqui no nosso campo, nosso modelo de querer. Então, dá para usar sim, mas use com cautela esse allFields igual a true, ok? Então, vamos aqui no nosso campo, nosso modelo e vamos começar a mudar ele justamente para essa sintaxe aqui e vamos ver se isso funciona.

**[01:34]** Vamos mudar aqui para a categoria, eu vou chamar de categoria domain, ok? Eu vou ter que importar de from source.domain.category import category as category domain para não ter conflito com esse category definido aqui beleza? então só fiz essa mudança e vamos ver se a nossa API continua funcionando olha que legal, continua funcionando como esperado e agora eu posso vir aqui e fazer strawberry.auto e fazer essa mesma coisa nas outras duas linhas assim e assim acredito que seja isso, deixa eu confirmar aqui na documentação perfeito, dois pontos, strawberry.auto, strawberry.auto e ele segue tudo, tá bom? inclusive se o campo é opcional ou não é opcional tudo isso continua funcionando rodei aqui, perfeito, atualizei continua funcionando conforme esperado, vamos fazer um teste só por via das dúvidas, eu vou tirar aqui a descrição e vou executar de novo, ele vai falar, olha eu não posso fazer uma query nesse field description no tipo category, ou seja, a gente não está mais expondo o field description para o nosso cliente, então isso aqui realmente está funcionando como esperado. E a gente vai fazer a mesma coisa com o meta.

**[02:46]** Então eu vou vir aqui, trocar isso para list output meta. Vamos importá-lo. Importei. E aí, aqui sim eu vou fazer o seguinte. Eu vou dar um pass e vou colocar all fields igual a true. Só para a gente ter as duas opções aqui no nosso projeto, tá bom? Então agora, mais uma vez, vamos rodar aqui, executar nossa query, olha que legal, já está vindo, continua vindo aqui o meta, sem eu ter que ficar definindo manualmente as coisas ali, né? E aí o result é onde eu falei que como eu estou utilizando o tipo genérico, eu vou manter, porque ele não funcionou pra fazer um tipo genérico que tem um outro dentro dele, tá fazer um tipo genérico que tem o outro dentro dele, tá bom? Mas, assim funciona, ainda assim, poupa muito tempo nosso. Então perceba que esse meta é esse meta daqui, está redando o ListOutputMeta, beleza? E por fim, aqui olha que legal, ao invés de eu fazer toda essa, como posso dizer, essa montagem aqui de lista, eu posso utilizar o seguinte, eu vou fazer, utilizar o método category.fromIdentic e aqui eu passo uma instância forCategory, emOutput, opa, category inOutput.data, então estou montando esse meu result ok, e aí no data é uma lista dessas entidades, e eu estou simplesmente utilizando esse método aqui, fromIdDentic que literalmente pega um objeto do PyDentic e converte para um objeto aqui do Strawberry que é um objeto GraphQL e já faz toda a parte de cuidar dos campos que estão expostos ou não de acordo com esse tipo e para o meta a mesma coisa eu posso simplesmente fazer meta.fromPyDentic output.meta beleza? meta.frontpidentic output.meta beleza?

**[04:28]** então com isso, teoricamente a nossa API fica bem mais simples a gente não precisa ficar redefinindo alguns campos, tá bom? nem com medo de errar a tipagem dele vamos atualizar e verificar que continua funcionando como esperado

---

← [Passando argumentos para a API](../m11-trabalhando-com-graphql/f342-m11-a03-passando-argumentos-para-a-api.md) · [Integrando com FastAPI](../m11-trabalhando-com-graphql/f342-m11-a05-integrando-com-fastapi.md) →
