---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Prometheus & Grafana"
modulo: "Rules e Alertmanager"
aula: 2
titulo: "Introdução a Rules no Prometheus"
duracao: "08:23"
status: transcrita
conteudo_id: 1435
video_id: "44a8dcbf-bf1d-4172-b911-150ab15fb181"
temas: []
---

# Introdução a Rules no Prometheus

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Prometheus & Grafana](../dp21-prometheus-grafana.md) › [Rules e Alertmanager](dp21-m06-rules-e-alertmanager.md)

← [Overview do Módulo](../m06-rules-e-alertmanager/dp21-m06-a01-overview-do-modulo.md) · [Recording Rules na Prática](../m06-rules-e-alertmanager/dp21-m06-a03-recording-rules-na-pratica.md) →

## Transcrição

**[00:00]** Vamos lá, vamos começar aqui então com o primeiro conceito que é extremamente importante no Prometheus, seja você utilizando alertas ou até para a otimização das suas queries, que é a questão das rules, que são as regras. Afinal de contas, Fabrício, o que é esse negócio de rules no Prometheus? As rules são expressões prompt carry que vão ser processadas em background no Prometheus. Muitas vezes quando nós vamos montar uma query, montar lá o nosso diagrama, nós utilizamos comandos prompt carry, que exigem uma computação, um processamento muito grande para montar o resultado daquela query. E aí, se você utilizar essas queries com frequência, o que você pode fazer? Você pode solicitar para o Prometheus, para ele de tempos em tempos, ele já fazer ali esse pré-processamento e armazenar essa query que você colocou ali, já como uma uma nova métrica que pode ser consultada pelo Prometheus, como se fosse uma View em um banco de dados. Quando você quer otimizar uma consulta em um banco de dados, você pode criar uma View, que vai ser um comando SQL, e quando você quiser chamar ali aquele comando, aquela query SQL complexa, você não vai copiar e colar ou então ficar executando sempre essa query para executar em tempo real. Você vai chamar ali aquela view e vai tratar ali como se fosse uma nova tabela. A expressão é exatamente isso. E eu tenho aqui dois tipos de rules. Eu tenho o recording rules, certo?

**[01:52]** E eu tenho aqui o Alert Rules. Qual é a diferença de cada um deles? O Recording Rules vai ser utilizado justamente para criar essa nova métrica, para criar essa nova, entre aspas, View que você vai utilizar no Prometheus. E o alert rules ele vai ser o que vai ser utilizado para criar os alertas. Então sem o uso de rules você vai ter que ficar o tempo inteiro executando o query sob demanda. Você vai ter que ficar o tempo inteiro pegando aquela query gigante com PROMPT PL e executando em tempo real. E também é claro que você não vai ter ali os alertas. Então, as rules vão funcionar aqui como uma fórmula de planilha ou como uma view de banco de dados, onde você define uma vez e ele vai ficar aí sempre recalculando e atualizando esse registro, facilitando a consulta, certo? E aí, um ponto muito importante é você entender essa diferença de recording e wallet. O recording sempre vai pré-computar e salvar como uma nova métrica.

**[03:04]** tá o Recording Rules de novo ele vai funcionar como uma View já o alerta não ele vai avaliar a condição e aí de tempos em tempos executando aquela query e vai gerar ali o alerta caso seja verdadeiro então putz sabe isso eu tenho ali um alerta que eu vou criar a gente vai fazer isso aqui só que a query dele a query desse alerta ela é complexa Ela é uma query muito grande. Você pode criar um Recording Rules, criar uma forma de pré-computar essa query, certo? Ele vai ali processar e salvar como uma nova métrica. E você usa esse Recording Rules lá no seu alerta. Então você consegue fazer essa combinação também porque o Recording vai pré-computar e salvar como uma métrica e o Alerting vai sempre consultar e gerar o alerta caso a condição aconteça. Então Recording você vai utilizar em dashboard e também em alertas e o Alerting você vai utilizar para fazer integração com o Alert Manager que vai processar e vai notificar a equipe.

**[04:17]** Legal. Agora, como é que eu faço para criar essas rules? Como é que eu faço para configurar isso no Prometheus? Até agora, nós configuramos tudo utilizando arquivos YAML. Então, aqui não vai ser muito diferente. A gente vai fazer da mesma forma. Nós vamos utilizar arquivos YAML para fazer essa configuração. Então, no caso da rules, eu vou fazer sempre num arquivo separado de rules, aqui um arquivo YAML também, Aqui eu botei como exemplo o rules.yml, mas você pode colocar vários. Desde que você crie os seus arquivos de regra de rules, e também adicione na configuração do Prometheus.yml. Então, sempre que você for criar uma rules, tanto de recording rules, de registro, quanto de alerta, você vai criar o arquivo .yml das suas regras, das suas rules, e vai configurar isso também no Prometheus.

**[05:20]** Eu peguei aqui um exemplo, a gente vai fazer isso na prática, mas eu peguei aqui um exemplo do arquivo de rules, e aí eu vou sempre criar aqui o meu grupo de rules, e aí vou nomear aqui o nome desse grupo, eu vou ter sempre um intervalo de processamento, de quanto em quanto tempo que ele vai processar aqui essa Query, certo? E aí eu crio aqui o nome, Eu defino também a expressão. Então, você sempre vai ter o nome do seu registro e também a expressão. No caso aqui, eu estou criando um Recording Rules. O Alert é diferente, a gente vai ver isso também. Cara, eu sempre vou ter esse tempo de processamento, vou ter aqui o nome e eu vou ter a expressão. Essa forma aqui de nomenclatura tem um padrão, a gente vai ver isso daqui a pouquinho. Então, aqui no caso, eu tenho dois grupos de rules e cada um tem aqui uma regra. Você vê que aqui eu poderia colocar regras diferentes, poderia ter mais regras aqui. Aqui, no caso, eu só tenho duas.

**[06:26]** E aí, o arquivo de Prometheus vai ter aqui a mesma estrutura, só que aqui eu vou definir aonde vão estar os arquivos de regra, certo? Então, aqui eu tenho o intervalo de processamento. Quando você não coloca, ele vai utilizar aqui o evaluation interval, certo? É esse período aqui que vai ser o default, mas você pode botar aqui definido por grupo, ou você pode até colocar, se você tiver vários grupos, colocar aqui por cada grupo. Beleza? Então, show de bola. O ponto importante aqui é quando a gente trabalha com as rules. Eu já acabei falando aqui que o evaluation intervalo coloca a frequência de processamento, o padrão é 15 segundos, mas você pode mudar aqui também. E um outro ponto importante, as rules são organizadas em grupos, como a gente viu ali no arquivo YAML.

**[07:22]** E aí, dentro do grupo, quando eu defino a minha regra dentro do grupo, as execuções vão ser sequenciais, e a ordem aqui importa. Então, se eu tiver aqui várias regras, vários registros, ele vai fazer sequencialmente o processamento, e a ordem aqui importa. Então, aqui eu vou botar o primeiro, depois o segundo, terceiro, e por aí vai. Aqui, no caso, só tem um. E aí, quando eu tenho grupos diferentes, como é o exemplo aqui, onde eu tenho um aqui, o SIO Availability e o SIO Latency, sobre a latência, esses caras vão ser executados em paralelo. Então é importante você saber isso, não só para a organização, mas também para o desempenho. Beleza? Bom, então agora vamos ver aqui como criar os nossos Alert Rules, que esse aqui nós estamos falando dos Recording Rules. Vamos falar agora sobre os alertas.

---

← [Overview do Módulo](../m06-rules-e-alertmanager/dp21-m06-a01-overview-do-modulo.md) · [Recording Rules na Prática](../m06-rules-e-alertmanager/dp21-m06-a03-recording-rules-na-pratica.md) →
