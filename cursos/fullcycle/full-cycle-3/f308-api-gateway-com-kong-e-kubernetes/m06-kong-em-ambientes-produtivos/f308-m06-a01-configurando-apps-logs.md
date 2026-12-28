---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "API Gateway com Kong e Kubernetes"
modulo: "Kong em ambientes Produtivos"
aula: 1
titulo: "Configurando apps logs"
duracao: "07:25"
status: transcrita
conteudo_id: 8973
video_id: "b33f60cb-6cc0-4673-9595-7fd6aec8df53"
temas: []
---

# Configurando apps logs

[Full Cycle 3.0](../../00-full-cycle-3.md) › [API Gateway com Kong e Kubernetes](../f308-api-gateway-com-kong-e-kubernetes.md) › [Kong em ambientes Produtivos](f308-m06-kong-em-ambientes-produtivos.md)

← [Aplicando cargas](../m05-iniciando-com-testes-de-carga/f308-m05-a03-aplicando-cargas.md) · [Configurando coleta logs kong](../m06-kong-em-ambientes-produtivos/f308-m06-a02-configurando-coleta-logs-kong.md) →

## Transcrição

**[00:00]** Bom pessoal, a gente fez a configuração do pipeline, a gente já rodou alguns testes de carga. Agora a ideia desse módulo é deixar um pouco mais perto, no ambiente produtivo, o nosso workload. Então a gente vai instalar algumas ferramentas, a gente vai exercitar o nosso pipeline e a gente vai adicionar alguns comportamentos no Congram. Primeiro, a gente fez monitoramento baseado no Prometheus. Isso já ajuda bastante, porque na verdade você já tem as métricas ali para você trabalhar e você consegue identificar se a sua aplicação está tendo um bom comportamento ou não. Nesse momento a gente vai adicionar mais um ponto para a gente entender o comportamento da nossa aplicação.

**[00:52]** A gente vai adicionar a coleta de logs. Ou seja, além do monitoramento pelo Prometheus, que a gente já tem, a gente vai adicionar a stack de coleta de logs. Então para começar a nossa brincadeira aqui, para exercitar o nosso pipeline, a gente vai criar as aplicações no Argo. Eu deletei todas as aplicações, o que a gente vai fazer agora? A gente vai criar novamente. Então a gente vai aqui na pastinha infra Argo apps. Se a gente olhar aqui, a gente tem aqui várias das nossas aplicações. O match, o championships, o matches e o players. O que a gente vai fazer? Dessa vez a gente já aplicou elas e a gente já mexeu com elas. A gente vai aplicar tudo de uma vez agora, nesse momento.

**[01:37]** E como que a gente vai fazer isso? A gente vai fazer o ctl apply menos f, passando o nome da pasta aqui, Argo apps, menos recursive, menos argo cd. Então na hora que eu fazer isso, se a gente olhar aqui no Argo, ele já vai começar a provisionar as aplicações. Lembra que o Argo é um GitOps Operator. Então nesse momento ele está indo lá no GitHub, vendo a pasta que eu configurei para o Realm e executando a criação desses artefatos no meu Kubernetes. Então aqui ele está, se a gente pode ver, está terminando aqui, está rodando provavelmente o levels pro, deu bom.

**[02:22]** O championships também já está tranquilo, todo mundo está funcionando bem aqui. O match está ready também, beleza, todo mundo certinho. Então na prática eu já tenho essas aplicações aqui rodando. O que a gente vai fazer agora? Agora a gente vai instalar a parte que a gente precisa da infraestrutura. Para fazer a coleta de logs. Então isso é importante porque, vamos lá, a gente quer que o Congue produza alguns logs, então a gente precisa de uma stack de coleta de logs. Uma parte importante, você pode usar qualquer ferramenta que faça a coleta de logs. No nosso caso a gente vai usar um conjunto de ferramentas que a galera chama comumente de AFK, que é a stack Elasticsearch, Fluentd e Kibana.

**[03:19]** Por que? Porque isso permite que eu suba lá um cara que colete, que é o caso do Fluentd, que eu vou mandar as configurações de ATCP do Congue, ele vai subir lá e ele vai mandar para o Elastic. Só o importante é que a gente vai começar a fazer o procedimento deles agora. A gente não fez nada. Então aqui você vai em infra com K8F, AFK, Elastic. Aqui tem um Values que a gente pode usar, se você quiser aplicar na mão está tranquilo, mas aqui tem um SH que vai ajudar você a fazer as configurações de uma maneira mais fácil, ele vai rodar tudo certinho. Então se você colocar aqui para rodar, aí ele está falando que eu já subi, muito provavelmente eu devo ter testado isso antes, só deixa eu vir aqui e apagar esse cara.

**[04:11]** Vamos lá. Elme, Delete, Elasticsearch. Deixa eu vir aqui agora. Vamos lá, agora eu acho que eu vou conseguir fazer esse cara. Beleza, eu acredito que ele vai começar a provisionar, né? Aqui, Fluentd, Elastic. Pods, menos Elme Models. Então se eu vir aqui, ele começou a fazer o provisionamento do meu Elasticsearch, então vai funcionar bem legal aqui. Vai começar, daqui a pouco ele deve ficar todo running. Lembra que nesse momento aqui o Elasticsearch vai tentar fazer a configuração do cluster, ele vai fazer algumas coisas aqui. Daqui a pouco a gente já volta aí que ele deve ficar pronto. No Fluentd especificamente, também tem um SH experto que vai fazer o provisionamento para a gente.

**[05:02]** A parte importante do Fluentd aqui, só a termos de curiosidade, você não precisa ser um experto nisso. Em geral, os times de infraestrutura podem te ajudar a isso. A gente fez com isso, a gente fez a configuração aqui para que a coleta do Fluentd aconteça via TCP. Então basicamente o que eu fiz aqui, eu coloquei que é um tipo JSON, o Kong manda no formato JSON, eu coloquei qual é a porta, coloquei qual é o host, coloquei o delimitador lá. Isso é importante porque é para fazer a configuração para o Fluentd mandar corretamente lá para o Elasticsearch. Vamos ver aqui o Elasticsearch, ele deve estar tudo provisionado, tudo certinho. Então agora a gente vai partir para o segundo passo que a gente vai instalar o Fluentd.

**[05:50]** Da mesma maneira, tem um SH aqui que a gente pode fazer isso aqui e ele vai muito provavelmente subir o Fluentd. Se a gente vir aqui com o ctrl-get pods-nlogs, eu criei o namespace logs, o Fluentd está running também, tudo certinho, então beleza, tudo ok por enquanto. E agora a gente vai terminando aqui, a gente vai subir o Kibana aqui porque a gente vai querer consultar. Lembrando, o Kibana, o Elastic é o datastore, o Fluentd é o coletor e o Kibana é a parte de visualização das suas configurações. Então com isso, a gente já tem, se a gente olhar aqui, com o ctrl-get pods, o Kibana está quase ficando running aqui, vamos dar uma olhada.

**[06:45]** Com o ctrl-get pods, daqui a pouco ele deve ficar running, vamos esperar um pouquinho. A gente já tem configurado a parte nossa de coleta de logs. Nas próximas aulas, agora a gente vai usar essa coleta de logs, a gente vai fazer a configuração de cada aplicação, como que eu faço para enviar os logs do Pong para essa stack que eu acabei de configurar e como que a gente pode consultar isso depois na tela. Então é isso, até a próxima aula que a gente vai começar a fazer a configuração da nossa coleta de logs. Até lá, pessoal.

---

← [Aplicando cargas](../m05-iniciando-com-testes-de-carga/f308-m05-a03-aplicando-cargas.md) · [Configurando coleta logs kong](../m06-kong-em-ambientes-produtivos/f308-m06-a02-configurando-coleta-logs-kong.md) →
