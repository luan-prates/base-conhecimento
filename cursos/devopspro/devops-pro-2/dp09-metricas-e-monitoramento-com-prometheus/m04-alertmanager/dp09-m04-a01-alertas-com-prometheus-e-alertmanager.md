---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Métricas e monitoramento com Prometheus"
modulo: "AlertManager"
aula: 1
titulo: "Alertas com Prometheus e AlertManager"
duracao: "07:56"
status: transcrita
conteudo_id: 221
video_id: "e8791bf1-5147-40cd-a628-c2873423827f"
temas: []
---

# Alertas com Prometheus e AlertManager

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Métricas e monitoramento com Prometheus](../dp09-metricas-e-monitoramento-com-prometheus.md) › [AlertManager](dp09-m04-alertmanager.md)

← [PromQL](../m03-consultando-as-metricas/dp09-m03-a01-promql.md) · [AlertManager no Docker](../m04-alertmanager/dp09-m04-a02-alertmanager-no-docker.md) →

## Transcrição

**[00:00]** Agora que você já sabe configurar o seu ambiente com Prometheus, executar as consultas de métricas utilizando o Promquery, está na hora de pensar em criar alertas para métricas. Isso porque não dá para ficar sempre ali olhando o dashboard o tempo todo. Tem hora que você não está de olho nos dados, mas nem por isso você tem que deixar de saber quando está acontecendo um problema. E para isso, eu preciso ter configurações de alertas. E o Alert Manager entra justamente para cumprir esse papel junto com o Prometheus. Então vamos entender como funciona o Alert Manager com o Prometheus e depois como implementar isso na nossa solução. Bom, o Alist Manager, como a gente viu quando revisamos a arquitetura do Prometheus, ele funciona justamente integrado com o Prometheus, não é o Prometheus que dispara as notificações.

**[00:56]** O Prometheus dispara um alerta para o Alist Manager e o Alist Manager vai ter todas as configurações de comportamento sobre o que fazer em relação a esse alerta para envio de notificações. Esses alertas podem ser agrupados e enviados em uma notificação só. Podem ser silenciados ou podem até ser inibidos, que a gente vai ver mais na frente como faz. Mas todo esse gerenciamento, toda essa regra do que fazer com alerta vai estar no Alert Manager. O Prometheus vai ter as regras definidas para enviar um alerta e a notificação, quem vai cuidar disso é o Alert Manager enviando para o Slack, para o e-mail, Telegram, enfim, o canal que você definiu.

**[01:42]** Para definir a configuração de alertas no Prometheus, eu tenho a configuração do Alert Rules, que é o exemplo que eu estou mostrando aí agora, onde eu tenho aqui os grupos de alertas, aqui eu tenho a definição dos grupos, só tem um alerta aqui, só tem um grupo de alertas e também uma regra, mas eu posso ter vários. E aqui eu tenho o nome do meu grupo e as regras que vão definir esse meu grupo. Eu tenho o alerta aqui com o nome do alerta, a expressão que é justamente o que que tem que acontecer pra disparar esse alerta. Então, aqui no caso, eu tenho que ter mais de uma requisição por segundo, tem que ter aqui um número maior que um para poder disparar esse alerta e aqui embaixo eu tenho a tolerância porque não necessariamente eu quero disparar esse alerta quando justamente esse valor passar exatamente de um eu posso dar uma tolerância porque sei lá eu aguento aí um minuto de requisições acima de um segundo de uma por segundo então coloca lá uma tolerância nesse for no fora eu tô colocando aqui no caso 30 segundos embaixo eu defino as leis que eu vou utilizar lá no meu alert manager para definir as rotas que esse alerta vai seguir lá no alert manager para gerar as notificações e em annotations eu coloco também atributos chave valor onde eu coloco uma mensagem que eu vou utilizar lá no alert manager para montar a notificação que vai ser enviada lá pelo canal que eu defini

**[03:25]** ok então a criação do alerta é feita dessa forma e o alerta ele tem três estágios ele tem um estágio de nativo que é quando não está acontecendo esse alerta o no nosso caso anterior aqui eu não tenho mais de uma requisição por segundo então ele vai ficar inativo até tem também o exemplo do mongodb fora caso anterior aqui, eu não tenho mais de uma requisição por segundo, então ele vai ficar inativo. Até tem também o exemplo do MongoDB fora. E eu tenho também o estágio pending. O pending é justamente aquele momento que está acontecendo ali o meu alerta, aconteceu ali a regra, só que ele está naquele range de tempo de tolerância. No caso ali que eu coloquei no for do exemplo, 30 segundos. Então, ele está ali por um período menor que 30 segundos.

**[04:11]** Caso passe esse valor de 30 segundos, aí sim ele vai ser disparado e enviado lá para o Alert Manager. Aí no Alert Manager, ele vai receber esse valor, aqui no caso eu tenho aqui um exemplo de disparo desse alerta está mostrando aqui o valor e no alert manager eu vou ter justamente o meu envio do alerta vou ter que o meu alerta o recebimento do meu alerta na verdade vou ter aqui o meu alerta recebido eu posso também silenciar ele posso agrupar aqui nesse painel e vou seguir o fluxo da regra definida no Alert Manager. Então funciona mais ou menos assim. Eu tenho o meu Prometheus, esse Prometheus vai gerar um alerta com uma regra e esse alerta vai ser recebido pelo Alert Manager. Ele vai passar por todas as regras que fazem parte do Alert Manager, vai verificar em qual regra ele se enquadra, e batendo na regra, ele vai justamente para o Receiver, que faz parte daquela regra.

**[05:17]** Aí sim, vai ser notificado. Mas não se trata apenas de fazer essa rota de alerta, regra, receiver e notificação. Eu posso fazer algumas brincadeiras aí com o meu alert manager, com essa regra dos meus alertas. Eu posso ser capaz de silenciar esse meu alerta. Por que eu vou silenciar? Porque pode acontecer o seguinte, eu estou lá com o meu alerta, disparei, putz, o sistema caiu. Só que eu estou trabalhando já nisso e eu vou ficar recebendo esse alerta o tempo inteiro? Não é legal, não faz muito sentido, eu já estou trabalhando nele. Então para não ficar lá enchendo o saco de quem está trabalhando com o problema, eu vou lá e silencio esse cara. Então ele vai ficar lá silenciado até que realmente o problema seja resolvido de um tempo, de um timing de uma hora duas horas, ele vai silenciar esse alerta e depois passado esse tempo ele vai continuar a disparar caso esteja acontecendo, aí você pode silenciar pode desabilitar esse silenciamento sem problema nenhum, mas é justamente pra não ficar perturbando o cara lá trabalhando na porcaria do problema, certo? Deixa o cara resolver essa merda. Eu também posso inibir um alerta, isso no caso que eu tenho um problema que está intimamente ligado a outro, por exemplo, eu tenho banco de dados que caiu, meu banco está fora, eu já vou enviar esse alerta de que o banco está fora.

**[06:45]** Mas, beleza, com o banco fora, a minha aplicação também vai ficar fora, ela vai cair. Então, vai ser disparado o alerta também da aplicação fora. Mas, faz sentido eu receber o alerta de que a aplicação está fora, sabendo que o banco de dados está fora? Talvez não. Então, eu posso inibir esse alerta da aplicação fora até que o banco de dados esteja normalizado. Então, assim, eu estou criando as minhas regras de inibição. E também posso agrupar, porque, digamos que deu uma pane geral, brother. Fudeu tudo. Pô, não faz sentido eu ficar ali recebendo uma porrada de mensagens ali de todos os sistemas fora. Eu posso pegar todos os alertas, agrupar em um só e enviar tudo de uma vez falando ó, isso, isso, isso aqui tá fora. Muito mais simples e muito mais eficiente pra quem tá recebendo essas notificações.

**[07:46]** Então, beleza. Agora que a gente sabe como funciona o Alert Manager, como é que eu consigo configurar o Alert Manager, vamos fazer isso na prática, metendo a mão no código.

---

← [PromQL](../m03-consultando-as-metricas/dp09-m03-a01-promql.md) · [AlertManager no Docker](../m04-alertmanager/dp09-m04-a02-alertmanager-no-docker.md) →
