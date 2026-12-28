---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Infra de Planos"
aula: 17
titulo: "Validando e convertendo os items paginados em stdclass"
duracao: "05:32"
status: transcrita
conteudo_id: 13202
video_id: "13ed4916-2b04-4453-9419-75518640f315"
temas: []
---

# Validando e convertendo os items paginados em stdclass

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Infra de Planos](f340-m09-camada-de-infra-de-planos.md)

← [Testando e validando os retornos do adapter de paginação](../m09-camada-de-infra-de-planos/f340-m09-a16-testando-e-validando-os-retornos-do-adapter-de.md) · [Melhorando o convert array to stdclass com casting](../m09-camada-de-infra-de-planos/f340-m09-a18-melhorando-o-convert-array-to-stdclass-com-casting.md) →

## Transcrição

**[00:00]** então agora a gente começa a validar esses itens aqui, então vou fazer de uma forma depois a gente refatora isso, então eu posso verificar aqui, primeiramente um count como alternativa, vou verificar se realmente atornou 15 que é o valor de full então eu espero que o total seja igual a 15, e já vai passar eu rodo aqui, passou, porque realmente bateu o valor de 15, ok, agora eu vou validar se está retornando um std class, eu vou pegar item por item, então vou pegar item por item desses itens aqui e validar isso, vou fazer aqui embaixo, a computadora fez um looping, mas eu vou fazer um ArrayMap eu pego aqui agora, posso passar uma function, a gente valida o item, o tipo vou completar, agora aquilo mais atrapalha do que ajuda, daqui a pouco eu faço isso, e aqui a gente passa os itens vamos verificar se cada item retornado aqui, ele é do tipo std class, então por ora eu passo aqui um item, seria um plano, entity, cada item é uma entidade, é um plano, certo, e agora eu faço um expect faço nossa entity, e eu vou verificar se o tipo dela, eu poderia verificar se ela é do tipo plano se eu tivesse obrigado a retornar um próprio plano, mas eu vou verificar se o tipo dela eu passo aqui o b, instance off, e aqui eu verifico se é do tipo std class, beleza, então estou verificando se o tipo é do tipo std class

**[01:48]** não vai dar um erro, porque os itens não é do tipo std class, mas do tipo do módulo, isso que vai falhar e realmente tem que falhar, falhou, maravilha, veja aqui, o nosso objeto não é do tipo std class, perfeito então o que a gente tem que fazer, eu vou vir aqui, vou criar um método onde a gente vai pegar o nosso pagination aloquente adapter, não vou retornar os itens, retorno a collection, que são os objetos do módulo então o que eu vou fazer, eu vou criar aqui embaixo um método privado, com arquivo function convert, ou chamar de resolveItems que eu vou pegar aqueles índices que eu tenho ali, e vou retornar um array, basicamente eu vou converter o meu array vou deixar documentado aqui, vou retornar um array que é do tipo std class, basicamente isso, ou posso fazer assim também beleza, então a gente está retornando um array do tipo std class, só que eu recebo uma collection, que é o que eu tenho ali chamado itens, e agora aqui eu tenho já esse código pronto, importo o nosso std class, e basicamente eu estou percorrendo item por item

**[03:32]** no nosso collection e convertendo esse item para um objeto do tipo std class, então veja que eu criei um objeto std class faço uma repush no nosso response, e no final retorno o nosso response com os itens, basicamente isso então a gente tem que mostrar, deixa eu chamar aqui, converte, collection, to std class, feito método criado, então agora vem aqui, ao invés de simplesmente chamar os itens, agora eu faço assim isso, convert, std class, aqui a gente passa o collection, o item está retornando um array, não está retornando um tipo especifico então o que eu posso fazer, posso vir aqui e deixar genérico, eu vou deixar tal nome, convert, array, std class e ok, estou convertendo item por item para o tipo std class, agora demora um pouco mais porque ele pega cada item para verificar o tipo dele e como cada tipo agora é do tipo std class, é exatamente o que a gente precisa, e se você quiser pegar um item especifico e validar o tipo dele e ele realmente retornar o valor correto, pode validar também, por hora, só para a gente ter ideia do que acontece aqui eu vou dar um dd a estes itens, aqui, vamos em debug, estes itens, e vamos ver o que acontece

**[05:21]** está aí, bonitinho, é um tipo bem genérico, é exatamente o que a gente precisa, então com isso a gente conseguiu converter com sucesso isto e bora continuar

---

← [Testando e validando os retornos do adapter de paginação](../m09-camada-de-infra-de-planos/f340-m09-a16-testando-e-validando-os-retornos-do-adapter-de.md) · [Melhorando o convert array to stdclass com casting](../m09-camada-de-infra-de-planos/f340-m09-a18-melhorando-o-convert-array-to-stdclass-com-casting.md) →
