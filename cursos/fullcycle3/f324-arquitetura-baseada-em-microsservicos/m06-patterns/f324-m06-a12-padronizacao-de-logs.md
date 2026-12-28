---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Patterns"
aula: 12
titulo: "Padronização de Logs"
duracao: "11:54"
status: transcrita
conteudo_id: 9336
video_id: "d11cca78-96ab-433d-8c4a-59c3e0d427d6"
temas: []
---

# Padronização de Logs

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Patterns](f324-m06-patterns.md)

← [Secret Manager](../m06-patterns/f324-m06-a11-secret-manager.md) · [Open Telemetry](../m06-patterns/f324-m06-a13-open-telemetry.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora que a gente começou a falar nesses pontos que acabam sendo um pouco espinhosos, existe algo que é muito, mas muito comum todo mundo deixar a desejar. E você tem que pensar e antecipar isso antes de você colocar essas coisas no ar. Provavelmente, e eu espero que sim, você já tenha ouvido falar em observabilidade. A gente tem um módulo específico sobre isso, tá? O que acontece? Na parte de observabilidade, normalmente a gente tem três vertentes aqui. Uma vertente é logs, outra vertente são métricas e outra vertente a gente tem tracing.

**[00:54]** Muita gente vai falar sobre esses pontos aqui, mas o ponto que eu queria falar sobre agora, nesse momento, é a parte de logs. E o porquê que eu estou querendo falar especificamente sobre logs? Log é uma parada que é o que vai salvar a sua vida. Basicamente, o que é um log? O log, vamos somente para a gente organizar as coisas, um log é o resultado de um evento. É algo que aconteceu aqui para a gente. Mas, o que acontece? Você já deve imaginar, você já deve ter trabalhado em algum momento, ter pegado stack tracing de alguma coisa, ou ido lá nos arquivos de log do seu servidor de aplicação, ou qualquer coisa desse tipo.

**[01:46]** O grande ponto é que a gente tem algumas situações que você tem que pensar agora quando a gente está trabalhando com logs, desde quando a gente está trabalhando inclusive com escala horizontal. Então a primeira coisa que eu quero colocar aqui, somente para a gente estar na mesma página, a gente tem uma VM1, pode ser um container também, VM2, e deu o problema aqui para mim. Então, o que acontece? Vamos imaginar que estourou um erro na cara do cliente, e você quer saber onde está o log. O que você vai fazer aqui? Você vai entrar nessa máquina, vai procurar o log, não achou, vai entrar nessa máquina, vai procurar o log.

**[02:36]** E isso aqui, se você está fazendo isso ainda, toma muito cuidado, porque você deve ter algo hoje em dia, espero que no seu sistema que você use, você tenha algo chamado de ASG, Auto Scaling Group, ou seja, é algo que de acordo com o seu volume, ele sai criando outras máquinas. Então a primeira coisa que você tem que tomar cuidado aqui é o seguinte, às vezes o seu log acontece, você tem um problema, estourou na cara do cliente, quando você vai olhar todas as máquinas, você já nem encontra o problema, porque essa máquina já foi destruída, porque ele está trabalhando com Auto Scaling, então você vai perder o seu log, e log é algo muito importante. Então, por padrão, o que você vai fazer?

**[03:24]** Você vai centralizar esses logs em um só local, estou dando um exemplo aqui, pode ser um Elasticsearch, legal? Então qualquer evento que acontece, você vai guardar esses logs aqui no Elasticsearch, aqui para mim. Até aqui, sem novidade, só estou recapitulando para você entender a importância dessa parada. Agora, o que acontece pessoal, o nosso maior problema aqui é o seguinte, isso aqui é uma aplicação 1, você vai ter 10, 20, 30, 50, 100 mil aplicações, e você vai ter que fazer isso para as mil aplicações.

**[04:09]** E como um microserviço chama o outro, chama o outro, chama o outro, eventualmente você não sabe, muitas vezes, aonde que deu o problema, ou quando você sabe que deu problema, você vai buscar aqui no Elasticsearch. Também, o padrão que está sendo guardado aqui, vamos imaginar que ele está colocando, ele está colocando aqui, por exemplo, o timestamp, aí ele coloca o nome do sistema, coloca o IP, e coloca o stacktrace aqui, que ele deu o problema.

**[04:56]** Agora, vamos imaginar que você vai olhar um outro sistema, e esse padrão está diferente. O IP veio aqui. O que vai acontecer aqui nesse momento? Quando você for buscar no Elasticsearch, as coisas vão começar a ficar confusas, porque cada log tem um padrão, e quando você vai buscar um log, é importante que todos estejam no mesmo padrão para facilitar a sua busca, para facilitar o tracing, para facilitar tudo. Então, o que acontece, e esse é o ponto que eu quero chamar a sua atenção, para você não esquecer em nenhum momento, os logs precisam estar padronizados.

**[05:49]** Então, você precisa de padronização de logs, e é uma coisa que parece boba, mas a gente não faz isso, padronização de logs. Às vezes você está trabalhando com Java, e o Java solta o tracing de um jeito, você está trabalhando com .NET, é do outro, com PHP é de outro, com Framework, com Spring é de um jeito, com Aravel é com outro. Então quando começa a acontecer isso, você vai ficar perdido nos logs, e vai ficar muito mais difícil você conseguir resolver os seus problemas. Qual que é uma forma legal para você resolver isso aqui, nesse caso? Minha opinião, SDK.

**[06:41]** Para todo mundo na empresa utilizar o mesmo padrão, e para isso, cria uma biblioteca, e essa biblioteca, o que ela vai fazer? Ela por padrão, sempre quando acontecer alguma coisa no seu sistema e ele logar, vai sempre sair todo padrão em todos os sistemas, e aí a coisa vai ficar muito mais simples. Então a padronização de logs é algo mais do que necessária para você conseguir varrer os logs e tudo mais, legal? Agora, a gente tem um outro ponto aqui que às vezes a gente esquece.

**[07:28]** Vamos imaginar, eu vou pegar um exemplo aqui no Google junto com vocês, Java Stack Trace Example, estou clicando em qualquer link aqui, tá galera? Ele gerou essa exception aqui, vamos dizer, o que que acontece? Aqui você tem que tomar um cuidado danado quando você for trabalhar com logs. Vamos imaginar que quando você vai olhar para os logs, os seus logs eles estão exatamente dessa forma. Qual que é o problema? O problema é que um sistema de logs por padrão, ele vai e ele gera um log por linha, sacou o que eu estou dizendo?

**[08:24]** Ele gera um log por linha, mas essa Stack Trace aqui que a gente tem, a gente tem várias linhas e a gente está falando do que? Do mesmo log, entendeu? Então o sistema que você for utilizar para log, você tem que fazer uma padronização do parsing do seu log para que quando isso aconteça, ele consiga entender o início e o fim de um log, para que ele ignore um log por linha, para que ele consiga pegar esse log e colocar tudo como um. Então unificação de, vou até escrever aqui, unificação de linhas para um log.

**[09:15]** Então o que acontece, como que você resolve isso? Aí vai depender muito dos sistemas que você está trabalhando, vou dar um exemplo. No caso da Elastic Stack, você tem duas formas básicas de resolver. A primeira forma, você tem uma ferramenta chamada Log Stash, e a Log Stash você consegue fazer essa padronização, ok? E daí você consegue falar, tudo que cai de log, ele olha, ele faz o parsing e manda o log para o seu sistema que você está gravando, ali no seu caso, no seu Elasticsearch. Uma outra opção, você pode ter, por exemplo, o Filebit, o Filebit é um agente, e esse agente, ele já tem uma série de padronizações de tudo quanto é tipo de log que a gente está mais acostumado.

**[10:21]** Então quando ele olha aquela parada, ele vê que é um endnex, por exemplo, ele sabe que é um endnex, ele sabe o padrão do log do endnex, então ele vai gravar naquele padrão. Porém, caso você tenha uma situação assim, que é um pouco inusitada, um pouco fora do padrão, você consegue fazer a configuração, muito simples de forma geral, inclusive lá no Filebit, onde o que ele vai fazer? Ele vai encender o começo, ele vai encender o final e vai gravar no formato certo ali para você, ok? Então pontos importantíssimos aqui para você lembrar, faz uma checklist, como que estão os logs da sua empresa hoje? Como que você está gravando?

**[11:06]** Se você não sabe nem como você está gravando, é porque você não pensou nisso antes e talvez para buscar logs você já tenha sentido alguma dificuldade quando você está trabalhando com diversos microserviços. Se você está começando nessa área de microserviços agora, é muito bom que você já comece pensando nesses pontos. E o que eu acho interessante, pessoal, desse nosso curso, é que se você pensar bem, a gente tem uma baita de uma checklist que você pode utilizar antes de botar um microserviço em produção e ver se ele está caindo, se a gente está pensando intencionalmente nessas checklists. Beleza? É isso aí, galera. Um grande abraço e até o nosso próximo vídeo.

---

← [Secret Manager](../m06-patterns/f324-m06-a11-secret-manager.md) · [Open Telemetry](../m06-patterns/f324-m06-a13-open-telemetry.md) →
