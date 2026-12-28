---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Caso de uso listagem de categorias"
aula: 5
titulo: "Padronizar o retorno do dto com TDD"
duracao: "04:25"
status: transcrita
conteudo_id: 10971
video_id: "a8651c5c-87ae-4da0-b91d-13445eee0bd7"
temas: []
---

# Padronizar o retorno do dto com TDD

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Caso de uso listagem de categorias](f339-m07-caso-de-uso-listagem-de-categorias.md)

← [Validar retorno do dto](../m07-caso-de-uso-listagem-de-categorias/f339-m07-a04-validar-retorno-do-dto.md) · [Melhorar o dto de output](../m07-caso-de-uso-listagem-de-categorias/f339-m07-a06-melhorar-o-dto-de-output.md) →

## Transcrição

**[00:00]** Uma dinâmica interessante que a gente pode fazer no nosso user case é o seguinte, hoje eu simplesmente estou pegando todas as categorias que o nosso repositório retornou para a gente e estou mandando aqui dentro de itens as categorias exatamente como eu recebi. Beleza, isso aqui funciona e está tudo certo, não tem erro algum dessa forma. Uma dinâmica que a gente poderia fazer é algo que a gente fez nesse cara aqui. Veja que nele a gente retornou esse objeto, ou seja, retornou um DTO personalizado, onde eu retornei não um ID exatamente como ela é, por exemplo, o Executive, retornei nesse padrão aqui. Isso que facilita depois o nosso response e a polarização dele para quem for utilizar esse user case.

**[00:47]** Então, eu poderia retornar cada item, converter cada item, ou seja, cada entidade, para fazer esse processo aqui. Então, como a gente faria isso? Eu tenho nossas categorias, que é um array, vou fazer um loop aqui nelas, então eu faço um forEach nas categorias, vou colocar pra dentro de categoria, vou ter aqui um objeto chamado itens, sendo um array vazio, e para cada categoria eu vou criar aqui dentro de itens, vou fazer um itensPush, um arrayPush, um arrayPush, pego aqui o nosso array, o nosso array de itens, vou usar nesse items esse meu aqui, não importa esse cara, e com isso eu consigo converter cada item desse nosso array para esse objeto aqui, correndo que a gente consegue padronizar os dados, legal?

**[02:03]** E agora aqui eu retorno os itens, se eu rodar agora o nosso teste vai falhar, tem que falhar mesmo, já que a gente mudou a implementação, porque ele espera uma coisa e retorna outra, veja que ele espera mobiliar de um jeito e retorna outro totalmente diferente, e vamos ver como é que ficou esse itens aqui agora, vou só dar um dd nesse itens, vamos ver como é que ficou, se ficou certo, num dd não existe né, dd só vai existir para geralmente a gente utilizar, enfim, já dá pra gente testar aqui, aí o que é que eu posso fazer agora, eu posso pegar aqui o nosso itens, na posição por exemplo, eu vou retornar um array, beleza, aí eu poderia percorrer item por item aqui, fazer um for each aqui também, no nosso teste para verificar item por item, aí eu posso fazer depois no teste de integração, acho que faz mais sentido verificar cada item, se está ok, muito mais, se eu quiser fazer um loop aqui, aí é que eu faço um expect, para verificar se cada item, ele é uma instância toBeInstanceOf de OutputCategoryTo, tem que aportar esse cara aqui, vamos aportar ele

**[03:44]** aqui, beleza, então estou verificando se cada item é realmente uma instância do nosso categório OutputTo, e vamos ver se aqui passa, e passou, então veja que a gente conseguiu padronizar também esse response, então com isso a gente teve uma dinâmica bem mais interessante, algo que depois a gente pode pensar em refatorar, é passar esses dados aqui, ou seja, a entidade para o nosso Output, e ele mesmo cria esse objeto e faz essa conversão lá dentro, enfim, saiba que eu acho que pode fechar pronta a aula para não misturar os tópicos aqui, então é isso aí, e bora para a nossa próxima aula.

---

← [Validar retorno do dto](../m07-caso-de-uso-listagem-de-categorias/f339-m07-a04-validar-retorno-do-dto.md) · [Melhorar o dto de output](../m07-caso-de-uso-listagem-de-categorias/f339-m07-a06-melhorar-o-dto-de-output.md) →
