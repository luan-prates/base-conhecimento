---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Caso de uso listagem de categorias"
aula: 4
titulo: "Validar retorno do dto"
duracao: "03:34"
status: transcrita
conteudo_id: 10970
video_id: "a9ebfb63-e432-4046-ac14-f2e4b32ea4a6"
temas: []
---

# Validar retorno do dto

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Caso de uso listagem de categorias](f339-m07-caso-de-uso-listagem-de-categorias.md)

← [Spies](../m07-caso-de-uso-listagem-de-categorias/f339-m07-a03-spies.md) · [Padronizar o retorno do dto com TDD](../m07-caso-de-uso-listagem-de-categorias/f339-m07-a05-padronizar-o-retorno-do-dto-com-tdd.md) →

## Transcrição

**[00:00]** Então agora a gente resolve uma verificação bem importante, que é o seguinte, hoje nosso DTO de saída é simplesmente relacionado a dados inválidos, ou seja, os valores não estão corretos, estão em quarentena. Então o que a gente pode fazer? Eu já estou garantindo que está na minha instância, ou seja, na instância do nosso output de saída, mas eu quero que os valores dentro desse output realmente sejam corretos. Então o que a gente precisa fazer? Eu vou pegar esse response, que é justamente a instância desse nosso e eu consigo verificar os itens, para verificar se eles realmente correspondem. Então aqui eu passo o meu VEX patch, vou pegar o nosso response, como ele é um DTO de saída, que é esse daqui, o que a gente tem? Nós temos os itens, então eu vou verificar se o itens pode verificar seu array, se não me engano é esse mesmo, deixa eu ver se ele existe.

**[00:53]** Beleza? Então estou verificando seu array. Próxima coisa que eu vou verificar é que eu já estou verificando o tipo do DTO, é opcional, até no nosso input eu podia verificar isso também. Verificação de array, ou próxima verificação que eu vou fazer. Eu vou verificar se esse array bate com esse cara daqui, com isso daqui. Mas vai ter uma variável para ficar mais fácil de testar, vamos chamar aqui de ResponseDTO, ResponseRepositor. Beleza?

**[01:39]** Então vou criar essa variável aqui, ResponseRepositor, e agora eu quero verificar se ele realmente está retornando um array desse formato aqui, ou seja, um array com as categorias. Vou pegar essa variável, e eu vou verificar se ele está retornando isso daqui. Vai falhar, obviamente porque não está retornando um array na posição 0 com a categoria, exatamente como está aqui. Maravilha! Então o que eu posso fazer aqui? Agora eu faço a implementação correta, eu pego esse Response, que é as categorias, que é o array de categorias que me retornou, ou seja, o array de entidades, e passo aqui. Perfeito? Então agora vai passar, e eu posso verificar também a quantidade. Eu vou pegar esse total, eu quero que ele seja, podia verificar se é inteiro, tudo mais, toBeInt, seria uma verificação interessante. E agora eu vou verificar se o total é igual a 1, que é a quantidade de itens que a gente retornou.

**[03:09]** Já falhou, obviamente, porque está retornando 0 ali, o valor que a gente fixou, e aqui eu posso simplesmente usar um count desse cara, um count dessa rede. E agora retorna a quantidade real que ele me retornou. Perfeito? Então com isso a gente criou essa dinâmica, onde eu garanto também que os dados aqui do nosso GTO realmente estão corretos, e é assim que tem que ser.

---

← [Spies](../m07-caso-de-uso-listagem-de-categorias/f339-m07-a03-spies.md) · [Padronizar o retorno do dto com TDD](../m07-caso-de-uso-listagem-de-categorias/f339-m07-a05-padronizar-o-retorno-do-dto-com-tdd.md) →
