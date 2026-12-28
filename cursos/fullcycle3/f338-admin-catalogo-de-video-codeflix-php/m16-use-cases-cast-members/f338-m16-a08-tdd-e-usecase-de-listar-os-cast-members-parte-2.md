---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Use cases cast members"
aula: 8
titulo: "TDD e usecase de listar os cast members parte 2"
duracao: "10:07"
status: transcrita
conteudo_id: 8070
video_id: "522e49ae-3fcd-4bbf-a73e-a1bda3f12d0d"
temas: []
---

# TDD e usecase de listar os cast members parte 2

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Use cases cast members](f338-m16-use-cases-cast-members.md)

← [TDD e usecase de listar os cast members](../m16-use-cases-cast-members/f338-m16-a07-tdd-e-usecase-de-listar-os-cast-members.md) · [TDD e usecase de atualizar o cast member](../m16-use-cases-cast-members/f338-m16-a09-tdd-e-usecase-de-atualizar-o-cast-member.md) →

## Transcrição

**[00:00]** Então, agora nós vamos criar o nosso GTO e finalizar aqui o nosso use case de listagem, de listagem de cache members. Então, deixa eu já definir aqui o namespace do nosso GTOs, com GTOs nós vamos fazer um comando de core, build case, GTO, cache member, data-bend-list, data-bend-list nós vamos ter aqui, list, cache members, input, porque esse input aqui vai ter filtros, ok, o fixo de GTO. Então, list, cache members, input, GTO. Beleza. Então, eu vou falar que esse cara vai receber isso, poderia passar um nil, mas aí a gente está fugindo do teste de continuidade, então tem que marcar isso aqui também. Vamos criar aqui o nosso mocked, mocked, input, GTO e nesse mocked, o que a gente pode ter? A gente tem o filtro, deixa eu ver se eu abri o nosso repositor, são as coisas que a gente tem que passar, não importa esse repositor, eu tenho que dar uma olhada depois.

**[01:26]** Não pode nem, a gente pode passar um filtro, a ordem, o page e o total page, que é o per-page ali. Legal. Então, filtro, ordem, page e per-page. Agora eu passo aqui, o nosso GTO no consultor, vamos no consultor, no método executivo. Agora eu venho aqui no nosso use case e recebo o nosso GTO. Ainda não existe, eu criei esse GTO primeiro. Neste, nem isso a gente definiu aqui. Então, o nosso GTO vai ficar dentro de source, core, use case, GTO, cache member, dentro de list, com o nome de cache member e input de GTO.

**[02:28]** Vou copiar de algum outro aqui, só para ver o namespace que está aqui, para enxergar para a gente. Vou tentar chamar de pageName, porque tem um namespace que é muito diferente de uns dos outros. Então, neste caso a gente pode receber, opcionalmente, filtro, a ordem, mais o per-page, opcionalmente, filtro, a ordem, mais o inteiro com o per-page e o total per-page.

**[03:14]** Embora o nome lá no nosso repositor está diferente, eu vou deixar diferente aqui para a gente ter um exemplo diferente. O total-page eu vou chamar de total-per-page. Então, recebe o filtro, a ordem, o per-page e o total-per-page. Vou chamar de total-per-page também, o importante é que a gente entenda a ideia. Beleza, o nosso GTO e a entrada está criada. Agora vem o nosso use case e a gente já tem ele aqui. Maravilha, o parâmetro que eu vou receber aqui tem que ser um tipo deste GTO.

**[04:06]** O próximo passo vem aqui no teste agora e eu vou garantir o retorno. Ou seja, agora o retorno tem que ser um GTO de saída. Vamos ter um output. Então, para me garantir que este é o retorno deste caso aqui, vamos retornar naquilo de GTO de saída. Então, eu faço um assert instance of e o que é que vai esperar? Vai esperar deste GTO de saída e aqui nós temos o retorno. Maravilha, vou comprar um tipo deste, talvez fale como um de output. Eu vou até aproveitar de algum outro aqui, porque o saída vai ser bem semelhante, inclusive o recurso que ele desse.

**[05:08]** Se você quiser criar uma classe e estender dela para aproveitar, já que está bem igual, para usar mais a orientação dos objetos, pode. Então, deixa eu ver aqui um de general, por exemplo, um de list e este de output aqui. Não tem que ficar duplicando isso toda hora. Então, beleza, eu vou retornar um array com os itens. Estes itens aqui são std class, enfim. O total, o currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, currentPay, o próximo é lastPay,

**[08:49]** thirdPay, thirdPay, thirdPay, thirdPay, thirdPay, thirdPay, thirdPay, thirdPay, thirdPay,

---

← [TDD e usecase de listar os cast members](../m16-use-cases-cast-members/f338-m16-a07-tdd-e-usecase-de-listar-os-cast-members.md) · [TDD e usecase de atualizar o cast member](../m16-use-cases-cast-members/f338-m16-a09-tdd-e-usecase-de-atualizar-o-cast-member.md) →
