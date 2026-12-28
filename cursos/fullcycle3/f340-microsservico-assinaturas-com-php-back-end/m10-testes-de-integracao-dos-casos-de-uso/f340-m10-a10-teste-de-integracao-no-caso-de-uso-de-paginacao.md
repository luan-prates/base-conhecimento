---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Testes de Integração dos Casos de Uso"
aula: 10
titulo: "Teste de integração no caso de uso de paginação"
duracao: "09:57"
status: transcrita
conteudo_id: 13267
video_id: "635a4263-da3f-478d-bb8c-612ced655a21"
temas: []
---

# Teste de integração no caso de uso de paginação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Testes de Integração dos Casos de Uso](f340-m10-testes-de-integracao-dos-casos-de-uso.md)

← [Teste de integração no caso de uso de retornar todos os planos](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a09-teste-de-integracao-no-caso-de-uso-de-retornar.md) · [Teste de integração no caso de uso de paginação testar tipo](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a11-teste-de-integracao-no-caso-de-uso-de-paginacao.md) →

## Transcrição

**[00:00]** Continuando, então bora aqui para o nosso próximo use case Então a gente fez o find, all plans, agora vamos fazer esse aqui, get plan use case get plans Ah tem sim, eu falei que não tinha o use case de porque se get plans use case eu podia ter colocado get paginate pra ficar mais coerente com o nome, porque veja que causa confusão ok, ok, ok, então vamos começar a brincadeira com este cara que é o mais complexo de todos, convenhamos de get plans, paginate, bem mais interessante dá pra mudar ainda, sim, erro vamos clicar aqui no nosso teste, core certo primeira coisa que eu vou pegar aqui, já pegar aquele hook aqui que facilita um pouco aqui a gente pega o nosso plans use case a gente passa na interface, então já aprendi dela bonitinho e tá ai, so so so get plans use paginate certo bora tocar o terror nisso aqui então a primeira coisa que eu vou fazer, vou importar o nosso model de plano

**[01:44]** primeiro para model eu faço model já tá pra mim, eu vou criar eu posso passar o count aqui, o total aqui, ou passo o count em registro então 50 não fica tão demorado, embora como tá utilizando o SQLite, então o SQLite é um banco extremamente rápido, então não afetaria tanto assim o desempenho beleza, então a gente tem 50 agora eu faço aqui 11 recebe 12 13 execute o nosso execute o que a gente espera ali de parâmetro aqui no nosso a gente espera aqui o nosso input plans gto input plans gto new input plans gto aqui eu posso passar um filter, eu posso passar um order, eu posso passar vários parâmetros eu vou deixar tudo com o valor default beleza então a primeira coisa que a gente faz é a nossa verificação como de costume, então expect faço nosso response e verifico um to be instance e verifico se tá no output plans gto beleza

**[03:24]** roda esse cara aqui a gente tá utilizando o nosso find plans coloca o nome aqui get plans tá tem um erro aqui falando em relação ao nosso argumento o argumento precisa ser ask ou desk entendeu certo entendeu onde veio essa exception também, isso é algo bem importante pra gente entender é bem legal a gente ir debulgando isso vamos pegar aqui o nosso input plans o nosso order não tem order na realidade né porque eu acho que lá no nosso repositório, vamos ver aqui pelo client onde é o nosso paginate paginate tem uma especificação bem interessante tem um order aqui order by vamos ver aqui se tem alguma coisa errada input order by input plans não tem order by a gente achou um erro primeiro erro, vamos pegar esse cara e já vamos corrigir ele vamos para um outro parâmetro aqui public

**[05:05]** de order by vou deixar com default de desk já tem aqui a realidade, só que está com o valor vazio está errado vamos ver aqui falta isso aqui um valor para o nosso order by então é realmente um erro, um erro no nosso input derrota agora provavelmente já corrigiu agora já está dando um outro erro aqui vamos entender por que sdclass recebeu um argumento um plano nosso front entity ele precisa ser uma entidade mas retornou um sdclass então qual que é o ponto?

**[05:59]** o que está pegando aqui? nesse cara aqui a gente está convertendo a entidade para o tipo sdclass ou seja, para o tipo output plan de tool mas a gente tem um pequeno grande problema porque nesse cara aqui nesse cara a gente está convertendo os itens de uma forma até bem elegante e para sdclass é mais fácil a solução seria reescrever esse cara aqui convertendo ele para uma entidade mas como ele é um caso genérico sinceramente não faz sentido eu refatorar esse cara aqui porque eu não sei qual é a entidade eu não sei que eu receberia a entidade no construtor mas não seria legal, não seria interessante então o que a gente pode fazer?

**[06:53]** eu refatorar esse cara aqui porque aqui eu não tenho uma entity a simulação ficou legal mas eu não tenho uma entity sim, na realidade um sdclass então eu mudo esse cara esse valorzinho aqui ou eu simplesmente por hora, removo isso aqui por enquanto vou comentar aqui aqui eu pego o nosso response aqui eu pego os itens método itens aí depois a gente refatora isso para converter cada item para um tipo específico, porque por enquanto a gente é um objeto genérico enfim vamos ver se tem erro ainda para ir mitigando esses erros um outro erro agora vamos ver porque previous page o argumento previous page precisa ser do tipo int mas recebeu um NULL por que está retornando NULL?

**[08:07]** quando um teste é importante para a gente ir valorizando esses valores previous page, esse cara aqui pode retornar NULL então o grande ponto é que nesse DTO aqui, eu preciso mudar essas entradas tudo na realidade pode ser NULL next page, pode ser que não tenha next page deixa eu pegar aqui o nosso pegar aqui o nosso presenter esse cara aqui que a gente acabou de chamar de adapter o nosso adapter aqui vamos ver o que pode retornar NULL então first page pode retornar NULL vamos ver aqui no nosso DTO o first page pode ser NULL o total per page total per page ele não é NULL mas o next page pode ser NULL previous page pode ser NULL current page não é NULL então tudo que é NULL previous page, next page e o first page deixa eu só ordenar esses carinhas aqui muito bom agora sim, mudei a ordem aqui provavelmente não vai dar certo porque a gente cadê o nosso case a gente utilizou o padrão dos nomeados

**[09:47]** ainda tem um erro o importante agora é a gente corrigir todos esses erros depois a gente vai aplicar nossas melhorias é isso aí e bora continuar

---

← [Teste de integração no caso de uso de retornar todos os planos](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a09-teste-de-integracao-no-caso-de-uso-de-retornar.md) · [Teste de integração no caso de uso de paginação testar tipo](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a11-teste-de-integracao-no-caso-de-uso-de-paginacao.md) →
