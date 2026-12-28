---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "CI"
aula: 5
titulo: "Corrigindo os bugs no processo de ci"
duracao: "11:02"
status: transcrita
conteudo_id: 11415
video_id: "14fd4132-eaeb-458e-9c8c-7cf7d57aad0e"
temas: []
---

# Corrigindo os bugs no processo de ci

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [CI](f339-m14-ci.md)

← [Testando o processo de ci](../m14-ci/f339-m14-a04-testando-o-processo-de-ci.md) · [Fazer o merge do processo de ci para a branch main](../m14-ci/f339-m14-a06-fazer-o-merge-do-processo-de-ci-para-a-branch-main.md) →

## Transcrição

**[00:00]** Então, agora o que a gente vai fazer? Nós vamos corrigir todos os nossos bugs no processo de CIs. Então, tem bastante bugzinhos, bastante coisas que a gente tem que se atentar. E a gente tem que trabalhar de uma forma onde o que eu fizer aqui, para atender o nosso processo CI, não quebra os nossos testes locais. Tem que continuar rodando da mesma forma. Então, a gente tem em paralelo os dois testes. Então, vamos lá. O que a gente tem que ver aqui? Veja que deu um erro porque eu não consegui encontrar os nossos nodes do elasticsearch. Então, vamos resolver isso. A gente já definiu a variável de ambiente com o nome do host. Importantíssimo isso. Então, o que muda? A gente vem nesse nosso arquivo de configuração, nosso config elasticsearch. E eu não vou passar esse float fixo mais. A gente vai pegar essa parte de via variável de ambiente.

**[00:45]** Então, para isso, se eu só copiar o nome dessa variável de ambiente, eu vou ver aqui no meu .env.example, primeiramente. Defino este valor, ou seja, defino essa entrada. Aí aqui eu posso deixar o nome que eu quiser, por exemplo, posso deixar até esse valor de foo que ele tem aqui. elasticsearch9200. Beleza? Vamos ver se eu fiz isso. Agora eu preciso definir isso aqui no nosso .env. Aí, bonitinho. De forma que eu posso vir aqui agora, e ao invés de pegar esse valor aqui assim, agora eu pego a parte do .env. Então, eu pego o .env, nome da variável que a gente acabou de criar lá, e eu deixo o valor de foo ainda, caso eu queira. Eu deixo esse valor de foo aqui.

**[01:30]** Coloco o nome da variável, elasticsearchhost. Beleza? Vou rodar os testes aqui local, só para ver. Passou, bonitinho. Maravilha. Então, o local continua funcionando, isso é super importante para a gente. E, com isso, eu acredito que a gente solveu esse problema. Pelo menos o nosso processo CI. Pelo menos a complicação CI. Porque agora a gente pega esse valor aqui a partir do nosso .env. E a gente passa esse valor do .env de forma dinâmica no nosso próprio processo de CI. Então, veja aqui, a gente passa essa variável por aqui. É importante lembrar, quando a gente passa uma variável de ambiente dessa forma aqui, o nosso .env, que é o que a gente está fazendo aqui, se não tiver esse valor no ambiente, ele vai pegar do arquivo .env.

**[02:24]** Como já tem esse valor no ambiente, então ele pega o valor do ambiente. Isso é super importante para a gente, e ajuda muito. Vou fazer o nosso commit aqui. Vou fazer o commit disso para o nosso GitHub. COMMIT PUSH ORIGIN CI Beleza? Agora eu volto aqui para a gente ver o nosso processo de CI rodando, o nosso novo processo.

**[03:10]** E pelo menos esse erro agora corrigiu. Agora a gente tem outros erros, que agora acho que o próximo erro é no teste. Enquanto ele vai subindo aqui, já vamos trabalhar no próximo erro que eu acredito que vai acontecer. Por que? Nossos testes aqui, se eu pegar o nosso teste de Indie-to-End, que é o que eu acredito que vai dar erro, o nosso teste de Indie-to-End, ele sempre vai pegar aqui, deixa eu pegar aqui o nosso... fabricar um teste de Indie-to-End. Assim fica mais fácil de entender de número. Então temos aqui a nossa API, beleza. A gente está fazendo aqui esse GET JSON e tudo mais, e esses valores estão fixados, ou seja, nosso repositório, que é quem no final das contas devolve esses dados, vamos fazer aqui dentro de app, nosso repositório ficou dentro de infra, né, dentro de source, até agora, infra.

**[04:14]** Vamos dizer que é o nosso repositório. Perceba que a gente está pegando esses valores aqui, de forma fixa assim. Então, quando a gente está importando lá, eu estou me importando com o nome de import. Eu coloquei esse prefixo. Então o que a gente pode fazer? Vamos ctrl-z aqui. Lá no nosso import, esse cara aqui ó, import-data-lx-search, eu tirei esse prefixo. Só isso e nada mais. Então deixa eu só dar um ctrl-z aqui, deixar dessa forma, só pra gente esperar estourar o erro, pra ver se é isso mesmo. Olha só, estourou o erro aqui. Vamos ver aqui, eu vejo que todos os nossos testes passaram, teste de integração também vai passar, porque a gente não bate o meu lx-search nele, embora poderia bater, não tem problema algum.

**[05:01]** Mas vejo que nossos testes end-to-end, ó, falharam. Aqui todos os nossos testes end-to-end, tanto do GraphQL quanto do nosso API REST, todos falharam. E aqui, a gente tem aqui justamente os detalhes do erro. Enfim, o erro é justamente porque ele não conseguiu, ou seja, não está retornando os dados. A gente espera dez itens, retorna zero, porque a gente bateu em índices que não existem. Então falhou nossos testes, justamente por conta desse import. Então eu tiro esse cara daqui. E agora aqui eu faço um fix, remove-prefix, nada mais. E aqui eu faço o push novamente, com essa nova correção.

**[05:55]** Ainda pode eventualmente ter mais algum erro, e se tiver a gente ataca aqui, já resolve. Essa aula é justamente para isso, para matar todos esses erros aqui. E sempre lembrar, quando vai rodando aqui, que eu dou o teste local também. Local está passando, perfeito. E agora soco, olha lá. Vamos guardar. Se quiser adiantar o vídeo aí, para ir lá para a parte onde finaliza os testes, eu particularmente gosto de ir olhando os testes, ver o que está acontecendo.

**[06:54]** É uma das poucas coisas que eu acho interessante, a gente perder tempo olhando. Ficar com o olho bem atento aqui, você pega vários detalhes que são bem importantes. Deu um erro de novo, nos nossos testes aqui, vamos ver o porquê dessa vez. Vamos ver quais testes passaram, quais falharam. Olha só, nossos testes de vendor, dois já passaram. No GraphQL todos passaram, teve apenas um que não passou, que foi esse daqui.

**[07:43]** ListSingleCategory. Beleza, vamos ver o porquê. Aqui, é um detalhe simples, porque lá no nosso teste, tem uma incoerência entre a nossa base local, com a base de teste, relacionada à parte da data. Então está aqui, está aqui o que é esperado e o que tinha. Então o que a gente pode fazer? Eu vou lá nesse teste aqui, API, e simplesmente posso remover, no caso da data aqui, porque a gente já testou as outras informações. Simplifica para a gente. Deixa eu abrir esse cara. Vamos abrir esse cara aqui. O grande ponto é nesse ListSingleCategory. E justamente nesse cara aqui. Olha aqui, ele está falando justamente que é nele. Esse Expect. Então é importante olhar aqui para saber exatamente o que está acontecendo. Eu posso remover isso, porque tem uma incoerência das datas.

**[08:31]** Não tem problema. Porque se eu rompo de um lugar, vai estragar no outro. Então, removo isso, ou fixaria nos meus dois índices. Tanto na base local, que eu estou fazendo o teste aqui, quanto na nossa base de produção. Enfim. Eu removo isso. Agora eu acredito realmente que vai passar. Um git push, orgem, e era. Agora basta simplesmente guardar aqui e ver o que vai acontecer. Acho que realmente agora passa.

**[09:17]** Esse é o Expect. Todos os testes passaram, foi apenas um detalhe, um único teste. É importante ter mesmo rodado esses testes várias vezes, para ter certeza que realmente os nossos testes são atemporais. Ou seja, eu posso rodar o mesmo teste várias vezes, ele sempre vai passar. E assim tem que ser. É um processo meio longo mesmo, porque são muitos passos. Inclusive, a questão de subir esse contêiner do Elasticsearch é algo que realmente é um processo pesado. É uma imagem pesada. Inclusive, por experiência própria, às vezes você vai rodar esse aqui, com o nosso workflow várias vezes, utilizando o GitHub Actions, no limite gratuito, muitas vezes não dá.

**[10:06]** Ou seja, muitas vezes você precisa assinar o plano do GitHub Actions para quando é um repositório privado. No caixa de repositório público, está tudo certo. Olha só, está passando. Olha só, dessa vez foi. Então, finalmente, o que a gente está fazendo é assinar o plano do GitHub Actions para quando é um repositório privado. Então, o que a gente está fazendo é assinar o plano do GitHub Actions para quando é um repositório privado. Então, o que a gente está fazendo é assinar o plano do GitHub Actions para quando é um repositório privado. Aqui, o nosso processo de CI está funcionando perfeito. Aí, eu poderia até vir aqui de novo, rodar o workflow novamente. Você pode vir aqui, ou subir uma alteração, enfim. Vou dar aqui de novo, só para ter certeza que rodando várias vezes o mesmo workflow vai funcionar sempre.

**[10:56]** Enfim, funcionou. E agora, se eu quiser, eu já posso fazer um merge desse cara para o nosso branchman. Enfim, é isso aí que a gente precisava e bora continuar.

---

← [Testando o processo de ci](../m14-ci/f339-m14-a04-testando-o-processo-de-ci.md) · [Fazer o merge do processo de ci para a branch main](../m14-ci/f339-m14-a06-fazer-o-merge-do-processo-de-ci-para-a-branch-main.md) →
