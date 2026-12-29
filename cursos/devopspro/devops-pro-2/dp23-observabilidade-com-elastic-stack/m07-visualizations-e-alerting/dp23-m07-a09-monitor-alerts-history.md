---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Observabilidade com Elastic Stack"
modulo: "Visualizations e Alerting"
aula: 9
titulo: "Monitor Alerts History"
duracao: "04:34"
status: transcrita
conteudo_id: 1548
video_id: "496c243c-807c-493f-9827-f1d6bdc5f157"
temas: []
---

# Monitor Alerts History

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Observabilidade com Elastic Stack](../dp23-observabilidade-com-elastic-stack.md) › [Visualizations e Alerting](dp23-m07-visualizations-e-alerting.md)

← [Create Rule](../m07-visualizations-e-alerting/dp23-m07-a08-create-rule.md) · [Stack Monitoring](../m07-visualizations-e-alerting/dp23-m07-a10-stack-monitoring.md) →

## Transcrição

**[00:01]** Fala pessoal, bem-vindos a mais uma aula e nesta aula nós vamos aprender como a gente pode monitorar todos os nossos alertas que foram criados na nossa plataforma. Então vamos lá. Vamos no nosso menu lateral, vamos em Stack Management e vamos aqui agora em Alerts. Olha que legal. Aqui nesta aba, a gente vai ter uma visão centralizada de todos os alertas que foram criados por todas as rulings, tá bom? Então a gente vai ver aqui qual que é o status atual do alerta, qual que é a feature na qual ele se encaixa, então poderia ser security, nesse caso é observability. Quando ele foi criado, então ele foi criado aqui ó, 11h32, tá bom? E quando foi o último update, que foi 11h42, nesse caso foi quando ele foi recovered. Aqui em 32 foi quando ele foi criado, quando ele foi triggered, e aqui foi quando ele foi recuperado automaticamente.

**[00:51]** Beleza? Após a gente ter mudado, na verdade, os pre-shows lá da nossa rule. Mas, no caso, seria quando o nosso serviço tivesse se recuperado e não estivesse mais dando erros. Legal. A gente vai ver aqui a categoria da nossa rule e exatamente qual que é a rule que triggerou esse alerta. Então, a gente poderia até clicar aqui e poder fazer o drill down aqui para a rule específica, tá bom? Para entender melhor quais foram as condições que geraram esse alerta. A gente pode voltar aqui. E uma coisa também bem interessante é que a gente pode fazer alguns filtros. Então, por exemplo, a gente poderia pesquisar por todos os status recovered. A gente poderia pesquisar aqui em cima por uma rule específica. A gente poderia pesquisar por tags. A gente poderia mudar aqui o time range. Então, tem várias coisas que nós poderíamos fazer nesta UI para ver de maneira centralizada todos os nossos alerts. Vamos lá. Vamos ver aqui, por exemplo, essa rule. Aqui a gente também tem a aba history dessa rule específica.

**[01:40]** Olha que interessante o que a gente pode ver. Podemos ver o tempo de duração de execução dessa rule, tá bom? Então a gente pode ver aqui uma média de quanto tempo ela levou para executar, isso é bem legal, porque às vezes a gente configura algumas rules que podem estar olhando muito para trás no tempo, ou seja, pegando uma quantidade muito grande de dados e tendo até mesmo problemas de performance por conta disso. Então isso aqui nos ajuda a ter uma noção de como a nossa rule está se comportando e se faz sentido as condições que foram definidas nela, dadas as métricas sobre como ela está se comportando aqui no nosso ambiente. Legal. A gente vai ver aqui responses, todas elas succeed. Isso é muito bom, porque esses responses aqui vão dando uma visibilidade se a rule efetivamente funcionou. Então, vamos ter alguns exemplos.

**[02:27]** Vamos supor que eu configurei uma action para enviar um e-mail, mas eu configurei, por exemplo, o meu usuário errado no meu connector para bater no e-mail. Ou seja, quando essa rule executou, Na hora que ela foi executar a minha ação, ela falhou. Então ela vai aparecer aqui como uma falha. Não foi que um alerta foi criado, não. Alguma coisa no setup da minha rule por si só falhou e não funcionou como esperado. Ou, por exemplo, eu tive algum problema de permissão do índice onde a informação de origem seria tratada para definir se aquele evento ia ou não dar match no meu threshold. Tive problema de permissão e na hora de fazer a query ele deu um permission denied. Também apareceria como uma falha aqui. Tá bom? Então, isso aqui vai dar uma visibilidade de como a rule está funcionando de forma operacional no conceito da rule, sim, mas não no conceito de criação de alerta, tá bom?

**[03:17]** Aqui, sim, eu vou ter uma visão sobre alertas. Então, eu vou ter aqui, por exemplo, a quantidade de alertas novas, a quantidade de alertas que foram recuperadas e quantas ações foram acionadas, porque eu não tinha uma ação para recover, eu só tinha uma ação que estava configurada para quando os meus eventos descem a match no meu threshold que foi definido na rule, ou seja, quando eu tivesse algum serviço que tivesse batido a quantidade de erros que foi definida na minha rule. Mas, caso ele se recuperasse, eu não tinha nenhuma ação pré-definida e por conta disso, as minhas actions só foram executadas quando o meu evento estava com a quantidade de erros acima. Beleza? E aqui eu posso ver todas as últimas execuções da rule e como ela vem se comportando. Qual foi o tempo de duração de cada uma dessas execuções, indicando que teve tudo como sucesso e que não teve nenhuma ação que foi acionada porque não teve nenhum evento que bateu esse threshold definido.

**[04:09]** Legal? Então, é assim que eu monitoro aqui as minhas rules dentro da Elastic Stack. Eu consigo ver de uma maneira centralizada, como eu mencionei aqui na aba Alerts, mas eu também consigo fazer o drill down disso na aba Rules para ter uma visibilidade melhor do que poderia ter acontecido com aquele alerta específico. Beleza, pessoal? Era isso que eu tinha para essa aula. Aguardo vocês na próxima aula.

---

← [Create Rule](../m07-visualizations-e-alerting/dp23-m07-a08-create-rule.md) · [Stack Monitoring](../m07-visualizations-e-alerting/dp23-m07-a10-stack-monitoring.md) →
