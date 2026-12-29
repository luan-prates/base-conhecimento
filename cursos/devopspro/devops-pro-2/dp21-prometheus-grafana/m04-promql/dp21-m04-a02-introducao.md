---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Prometheus & Grafana"
modulo: "PromQL"
aula: 2
titulo: "Introdução"
duracao: "07:53"
status: transcrita
conteudo_id: 1379
video_id: "6da8430b-ac65-460b-9be3-19b9c819a7b5"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Prometheus & Grafana](../dp21-prometheus-grafana.md) › [PromQL](dp21-m04-promql.md)

← [Material Complementar](../m04-promql/dp21-m04-a01-material-complementar.md) · [Fundamentos](../m04-promql/dp21-m04-a03-fundamentos.md) →

## Transcrição

**[00:00]** Fala aí, beleza? Vamos começar agora o nosso próximo capítulo do curso de Prometheus. E esse capítulo aqui, ele é extremamente importante, por quê? Até agora, você aprendeu a instrumentar a sua aplicação, a colocar ali as métricas expostas para o Prometheus coletar. Nós conseguimos coletar as métricas da aplicação e também do ambiente Kubernetes, mas falta um ponto aqui muito importante, que é a consulta, como é que eu faço para consultar as métricas da minha aplicação, do meu ambiente, do meu cluster Kubernetes, não importa, do que você quiser. Então esse módulo tem justamente esse objetivo, ensinar você como consultar as métricas utilizando o PromQL.

**[00:49]** que é a linguagem utilizada pelo Prometheus para consultar as métricas coletadas por ele. Então, o que você vai aprender aqui? O que é o PromQR, como construir as suas consultas para consultar as suas métricas, entendendo aqui os principais recursos do PromQR, utilizando funções e por aí vai. Mas antes, eu quero mostrar para você aqui sobre o projeto que nós vamos utilizar. Ah, Fabrício, mas espera aí, não é o mesmo projeto que a gente utilizou antes? é sim, mas eu fiz algumas alterações aqui nele e eu quero explicar para você. Então vamos lá, deixa eu abrir aqui a minha tela. Beleza, já está aqui aberto. O que acontece? Lá atrás, quando nós instrumentamos a nossa aplicação, eu utilizei a biblioteca padrão do Prometheus para aplicação, a biblioteca padrão ali em Python, certo? Mas a nossa aplicação web, ela estava utilizando ali, na verdade ela ainda está utilizando, um framework para aplicações web, no caso aqui o Flask, certo? E o que acontece com isso? Algumas métricas do que nós instrumentamos antes, como por exemplo a consulta em certos endpoints, você já deve ter pensado que, putz cara, implementar em todos os endpoints daria um certo trabalho eu teria que colocar aqui o registro de métricas em cada endpoint e copiar e colar e ir mudando as nossas labels ali em cada endpoint ou se você já está um pouco mais avançado em relação a Python você pode ter pensado em pegar um middle e colocar ali para interceptar as requisições que vão chegando ali na aplicação. O Flask, FastAPI, todos esses caras têm recursos como esse. E alguém já pensou nisso? Em como simplificar a instrumentação de aplicações dependendo da biblioteca que você está utilizando. Se você está utilizando o Flask, tem ali biblioteca de Prometheus específica para o Flask.

**[02:54]** Se você tem ali o FastAPI, mesma coisa. Django, Node, AspNet, Java, não importa. É muito provável que a tecnologia que você está utilizando, o framework que você está utilizando, tenha ali uma biblioteca de instrumentação específica para ele. Então, aqui nesse start, aqui nesse ponto de partida dessa aula de PromQL, eu tenho aqui o projeto, o mesmo projeto que a gente utilizou antes, só que utilizando a biblioteca do flask específica para o Prometheus. Então várias métricas que a gente utilizou antes, agora eu vou coletar de uma forma diferente utilizando aqui essa biblioteca específica para o flask. Ah Fabrício, como é que eu faço para fazer a instrumentação? Eu vou deixar esse código disponível para vocês, vou deixar também a documentação, E eu não vou mostrar aqui especificamente porque você vai ver que é muito parecido com o que a gente já fez. No caso, vai ser até mais simples do que a gente já fez. E acaba que cada framework, Flash API, Flash, Django, vai ter a sua biblioteca, sua forma de implementação. E aí, cara, seria muito mais do mesmo.

**[04:12]** Então, se você está utilizando o FastAPI, procura na internet, pesquisa, que provavelmente tem uma biblioteca muito similar. Esse código vai ficar disponível para você consultar e a gente vai utilizar aqui em todo o conteúdo desse capítulo, certo? Então, Aqui, o que eu fiz foi simplesmente alterar isso. O resto está igualzinho. Eu vou abrir aqui. Eu tenho o cluster Kubernetes, cubctl get all, certo? Eu tenho aqui o nosso cluster Kubernetes rodando. Aqui a nossa aplicação. Eu tenho aqui o Postgre também. O Postgre está lá com aquele container como sidecar, coletando as métricas do Postgre, o exporter do Postgre. Ele está ali vinculado ao meu pod. A aplicação, ela está rodando aqui. Eu tenho aqui, deixa eu pegar aqui.

**[05:12]** Eu tenho aqui a minha aplicação já rodando nesse IP aqui. Cadê? Vou pegar aqui, continuar no site. Já está rodando. E eu tenho aqui também, rodando no meu cluster, o meu Prometheus. Vou pegar aqui, get namespace, monitoramento, kubectl get all, menos n, monitoramento. Eu simplesmente coloquei em um outro namespace. Conceito de Namespace e Kubernetes tem lá no curso de Kubernetes, não vou entrar aqui em detalhe, mas eu coloquei em Namespaces separados. Então, se eu pegar aqui, e botar o IP aqui do Prometheus, eu vou ter acesso ao Prometheus da mesma forma. Então o ambiente está igualzinho, a única coisa que eu mudei foi a biblioteca. Se você der uma olhada aqui, você vai ver que algumas métricas estão um pouco diferentes.

**[06:13]** Eu tenho o registro das métricas e você vê aqui, o durationSecondsBucket não tinha esse cara aqui, o FlashHttpRequest. Na verdade, ele é aqui o meu histogram com cada um dos endpoints. Você vê que ele me dá aqui o tempo da requisição aqui em formato histogram, levando em consideração aqui as faixas, os buckets de tempo. e aqui ele tem separado por cada endpoint. Então, você vai ver aqui que cada endpoint que eu for chamando aqui da aplicação, ele vai mostrando. Então, acaba que é um pouco mais padronizado. Então, aqui tem Duration Seconds, tem aqui várias outras métricas, beleza? Então, basicamente, foi essa a alteração que eu fiz aqui.

**[07:02]** no projeto, certo? Mas a gente vai ver isso conforme for passando aqui o nosso capítulo, beleza? E consultando aqui as métricas, certo? Então é só isso. Alteração simples que eu fiz aqui. O ambiente tá igualzinho do capítulo anterior. É só você pegar aí o código fonte com as alterações, o manifesto, tudo certinho e aplicar no seu ambiente. Lembrando que aqui eu estou utilizando o ambiente na Distortion, estou rodando aqui em ambiente de cloud, mas você pode rodar no KIND, você pode rodar no K3D, você pode rodar em diversos ambientes diferentes de Kubernetes, certo? Então, é só você ter aí o seu ambiente de Kubernetes focal, aplicar e está tudo certo, certo? Então, vamos lá agora entender mais sobre o Promcare.

---

← [Material Complementar](../m04-promql/dp21-m04-a01-material-complementar.md) · [Fundamentos](../m04-promql/dp21-m04-a03-fundamentos.md) →
