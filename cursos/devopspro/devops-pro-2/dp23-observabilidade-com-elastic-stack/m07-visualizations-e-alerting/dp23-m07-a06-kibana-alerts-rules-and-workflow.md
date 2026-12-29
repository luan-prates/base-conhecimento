---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Observabilidade com Elastic Stack"
modulo: "Visualizations e Alerting"
aula: 6
titulo: "Kibana Alerts (Rules and Workflow)"
duracao: "06:39"
status: transcrita
conteudo_id: 1545
video_id: "f3b98bd2-5707-46a6-8d39-08368c7632ad"
temas: []
---

# Kibana Alerts (Rules and Workflow)

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Observabilidade com Elastic Stack](../dp23-observabilidade-com-elastic-stack.md) › [Visualizations e Alerting](dp23-m07-visualizations-e-alerting.md)

← [Import and Export Dashboards](../m07-visualizations-e-alerting/dp23-m07-a05-import-and-export-dashboards.md) · [Rule Types](../m07-visualizations-e-alerting/dp23-m07-a07-rule-types.md) →

## Transcrição

**[00:01]** Fala pessoal, bem -vindos a mais uma aula e nessa aula falaremos sobre o nosso sistema de notificação dentro do Elastic Stack, vulgo Kibana Alerts, tá bom? O Kibana Alerts é justamente agora a nossa feature que a gente vai utilizar no Kibana para poder fazer o envio de notificações para sistemas externos quando determinados alertas forem criados a partir de alguns determinados free shows. Então... Para que a gente comece a entender o que são os Kibana Alerts, como é que eles funcionam, a gente primeiro precisa entender o que são as Rules, que são justamente as nossas regras, elas que vão criar os alertas, elas que vão ter uma ação configurada, elas que vão ser esqueduladas, elas são os objetos principais que nós vamos utilizar aqui dentro desse contexto. Então vamos lá, primeiramente vamos entender o que são essas Rules. E ações.

**[00:57]** Condições. O que precisa ser detectado? É justamente o nosso threshold, tá bom? Aqui a agenda é quando ou com que frequência as verificações de detecção devem ser executadas. E as ações é o que acontece quando uma condição é detectada com sucesso. Tá bom? Então, esse é o... Corta. Essa é a premissa de como uma rule funciona, ela precisa desses três componentes principais. Então vamos lá, vamos tentar utilizar um exemplo para tentar identificar como funciona o comportamento dessas rules. Então vamos lá, quando a gente está monitorando os servidores, essa questão... Por exemplo, a gente precisa verificar se o uso médio de CPU está ou não acima de 90 % em cada servidor nos últimos dois minutos.

**[01:44]** Então, essa daqui é a nossa condição. Então, aqui é que a gente vai definir exatamente qual é a regra que vai ter que ser verificada de tempos em tempos para que a gente tenha uma visibilidade maior do nosso ambiente. Nesse caso aqui, a gente está fazendo monitoramento do uso de CPU. Então... Agora vem a questão da agenda, que é o schedule, que é justamente de quanto em quanto tempo que isso vai ser verificado. Então aqui eu quero verificar a cada minuto. Então a cada minuto, essa rule vai executar uma checagem, ela vai executar por debaixo dos planos uma query nos dados que estão sendo armazenados no Elasticsearch, para verificar se existem documentos, se existem eventos que estão batendo esse threshold definido, essa condição que foi definida na rule. Caso esteja, a gente precisa tomar alguma ação. Nesse caso aqui, nesse exemplo, a ação é o envio de uma mensagem de e -mail via SMTP com o assunto CPU em aquele mustache variable, justamente onde vai ser substituído o nome do servidor que está com alto uso de CPU e qual que é o uso de CPU atual dele.

**[02:48]** Então, é assim que funciona a lógica por detrás de uma rule. Essa é a lógica básica, mas agora vamos fazer o seguinte. Melhor do que entender simplesmente o funcionamento básico da rule, é tentar entender qual é o fluxo que o Kibana segue aqui, de ponta a ponta, até que essa ação seja disparada. Então vamos lá. Vamos tentar analisar melhor aqui esse nosso caso de uso. Então vamos lá, o primeiro passo é que a gente tem os dados sendo ingeridos no Logstash. Aqui no nosso exemplo, no decorrer das aulas que nós seguimos, seriam, por exemplo, os nossos logs que estão sendo ingeridos, as nossas métricas de servidor ou de Kubernetes, ou até mesmo os nossos traces de APM, tá bom? Então, aqui são os dados ingeridos. Legal. Outra coisa, eu vou precisar criar uma definição de uma rule, que é justamente onde eu vou definir esses pontos que eu mencionei acima, que são as nossas conditions, schedule, aqui o index que vai ser utilizado como origem, e também as nossas actions, as nossas ações que vão ser tomadas a partir do momento que alguma dessas rules mede com a condição que foi definida. Legal.

**[03:51]** Terceira coisa, schedule, que é de quanto em quanto tempo essa rule vai ser executada para... pegar esses dados, analisar esses dados que estão sendo armazenados no Elasticsearch e tomar alguma ação por cima disso. Legal. Aqui vai ser a query execution, que é justamente qual vai ser a condição que nós vamos definir. Por debaixo dos panos, nada mais vai ser do que uma query que vai ser executada no Elasticsearch. Aí a gente tem algumas rules que vão abstrair a query que vai ser executada, enquanto outras vão nos permitir ter a flexibilidade de nós mesmos definirmos qual é a query que nós queremos executar para dar match naquela rule. Tá bom? Vamos lá. Tenho minha condição, tenho meu schedule, tenho minha definição da minha rule, tenho tudo isso. O que vai ser feito agora? A partir do momento que essa rule executa, ela vai dar uma dessas três condições aqui. Ela vai dar no alert, ou seja, não deu match, não bateu o threshold definido na rule.

**[04:47]** Active alert, ou seja, nesse caso ele deu match com o que foi definido na rule. E recovered, que é justamente um alerta que estava ativo e que agora não está mais ativo. Legal, ele se recuperou. E a partir disso, para cada um desses estados aqui de alert, eu posso tomar alguma ação. E essas ações são diversas, porque dependem muito de qual conector eu vou estar utilizando para fazer uma ação. Eu posso, por exemplo, enviar um e-mail. Caso, por exemplo, um alerta seja ativo ou seja recuperado, eu posso mandar uma mensagem no canal no Slack. Eu posso conectar com um webhook para qualquer aplicação externa. Então, por exemplo, é muito comum a gente ver situações de integrar isso daqui com um serviço Sinal. Então, utilizar o webhook do serviço Sinal para criar um ticket lá para que o time responsável atue no chamado.

**[05:36]** Ou, por exemplo, outros sistemas de tickets, como, por exemplo, a questão de... Salesforce, Zendesk, então a gente pode... PagerDuty também pode ser muito utilizado nesse tipo de situação. Então existem diversas aplicações, diversas ações que podem ser tomadas aqui por acaso uma alerta seja ativa ou até mesmo recuperada. E por último, A gente pode ver também toda a história de alertas que foram executados. Então, todos esses alertas que foram recuperados, que foram criados por si só, que foram disparados, todos eles vão ser armazenados... E índices no Elasticsearch, então eles são consultáveis para que a gente possa fazer um tracking de toda a história e de como o nosso ambiente tem se comportado no decorrer do tempo. Beleza? Pessoal, essa aqui é a explicação sobre o Kibana Workflow aqui referente aos Alerts e também sobre o que são as Kibana Rules e como a gente vai entender melhor o seu funcionamento no decorrer desse módulo.

**[06:34]** Beleza, pessoal? Aguardo vocês na próxima aula.

---

← [Import and Export Dashboards](../m07-visualizations-e-alerting/dp23-m07-a05-import-and-export-dashboards.md) · [Rule Types](../m07-visualizations-e-alerting/dp23-m07-a07-rule-types.md) →
