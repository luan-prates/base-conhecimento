---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Final"
aula: 3
titulo: "Criando a API"
duracao: "07:54"
status: transcrita
conteudo_id: 13643
video_id: "47b48a36-5f17-4e9f-974e-7550d7375b8c"
temas: []
---

# Criando a API

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Final](f340-m14-final.md)

← [O que foi feito](../m14-final/f340-m14-a02-o-que-foi-feito.md) · [Teste de e2e na API](../m14-final/f340-m14-a04-teste-de-e2e-na-api.md) →

## Transcrição

**[00:00]** agora para fechar a última ponta do nosso projeto, o que a gente vai fazer? nós vamos criar agora a nossa API basicamente é isso, então para não ficar uma ponta solta no nosso projeto eu vou criar pelo menos o controller e a API de plano e depois disso você pode estender para os demais, enfim vamos lá vou acessar aqui o meu terminal, vamos criar aqui o nosso controller PHP artisan, é bom como eu estou rodando aqui com o remote container dentro de um container, então quando eu dou um ctrl j ou comand j ele já abre dentro do meu container app PHP artisan make 2.controller eu vou deixar ele dentro do namespace API e eu vou chamar ele por exemplo plan-controller ou plan-api-controller enfim, eu vou passar ele aqui com um --api-resource --api na realidade pronto, porque ele já cria com o padrão rest que plano é esse que a gente precisa, certo?

**[01:21]** então está aqui, maravilha, então vamos lá eu poderia usar várias estratégias aqui do nosso controller mas, eu podia também trabalhar por exemplo, criar um controller para cada action e cada controller chamaria um próprio use case, poderia mas aqui, nesse caso pelo menos de plano aqui, como segue um padrão rest dá pra seguir aqui tranquilo então primeiramente, nesse index, a gente vai fazer a listagem, vamos lá eu vou, já está aqui o nosso use case que faz a listagem então toda a nossa lógica já está implementada get all, a gente colocou o nome, get paginate lembrar aqui o nome, como tem vários use cases dentro de source, plan, location, case a gente tem aqui o find all para recuperar todos e a gente tem o get plans, este então eu vou injetar ele aqui, get plans use case, maravilha eu vou injetar aqui a nossa class request também, que eu vou precisar dela request, e vamos lá então que eu pego o nosso use case case, e o nosso método execute aqui ele espera um new input plan get all um new input plan get all e o que a gente passa aqui, tem que passar o filtro esse filtro aqui pode ser nu, quando não tiver próximo, order, order by

**[03:07]** coleta aqui para mim, task, maravilha, page e por último o total per page aqui se eu quiser deixar esse parâmetro diferente também page está ok, order by está ok, mas esse total aqui eu posso colocar ou chamar simplesmente per page, aí tanto faz então aqui a gente tem o nosso execute, ele vai me retornar os nossos planos como eu vi ele retornou o plano, como é um api varch, basta simplesmente eu devolver isso então eu faço aqui, vou criar o nosso resource para retornar isso se eu fizer o retorno aqui do próprio plano, o Laravel já consegue converter isso para um objeto JSON e já faz certinho mas a gente tem um contrato da API, um formato que é para retornar isso PHP, artisan, make, .resource, plan, resource agora eu retorno aqui o plano, plano, resource retorno a collection, a collection aqui eu tenho que converter o nosso planos vou converter esse cara aqui, faço uma collection, retorno o nosso planos retorno os itens e aquelas informações adicionais, o merit, o prevai eu posso passar aqui, outro ponto que eu podia abordar também, se você quiser explorar mais partners eu podia utilizar um decorator, em outros projetos eu utilizo um decorator

**[04:50]** onde eu faço um wrapper desse plano aqui, e eu não preciso refazer esse cara que eu vou fazer aqui agora porque aqui eu faço com additional, e aqui a gente passa informações adicionais, justamente o meta agora vamos ver se ele completa para mim, então total, last page, first page, next page, prevai, pronto é isso, retorno o total de itens, last page, first page, next page e previous, acho que é só isso que retorna então se eu não quiser fazer tudo isso aqui toda vez, em todos os controles eu posso criar um wrapper, um decorator, para envelopar e fazer isso daqui beleza, aqui está ok, é isso que a gente precisa então aqui está pronto, e o que a gente vai fazer então na próxima aula?

**[05:41]** vamos criar um teste para isso daqui, antes disso, vamos fechar nossa API vou no link de routes, já não tem API, então a gente já faz ela php, artisan, api, install, se não me engano é isso mesmo, install API php, artisan, install, api fazendo algumas configurações aqui, ele baixa o sanctum também, a gente vai utilizar o sanctum, que não é o caso o que é importante que ele vai gerar para a gente é o nosso arquivo de API aqui ó, a vi, ele já registrou esse arquivo ali também o nosso prep, route, patch, no caso eu vou já colocar um api resource para declarar todos os endpoints vamos aqui de planos, e aqui eu chamo o nosso plan caller vamos precisar de um nome que ele já coloca automaticamente, e é isso então nossa API fechou já, o que a gente precisa fazer é testar ela ele colocou algumas coisas a mais que a gente nem precisa, deixa eu rodar aqui rodar aqui, ah tá, existe a tabela, ok, enfim o seu provavelmente não vai dar, porque eu já tinha rodado esse teste antes

**[07:22]** dentro de config ele colocou o sanctum, só para a gente ver o que ele fez, aqui o bootstrap foi só para registrar o nosso arquivo aqui ó, registrou o nosso arquivo de API, gostaria de ter feito isso também se eu quisesse registrar aqui o nosso API, certo, database, ele incluiu esse arquivo de migration justamente o que estava duplicado no meu banco de dados e tá pronto, nossa API fechou agora, a gente depois implementa os outros endpoints mas agora o grande ponto é fazer o teste para testar isso daqui, é isso aí e bora testar

---

← [O que foi feito](../m14-final/f340-m14-a02-o-que-foi-feito.md) · [Teste de e2e na API](../m14-final/f340-m14-a04-teste-de-e2e-na-api.md) →
