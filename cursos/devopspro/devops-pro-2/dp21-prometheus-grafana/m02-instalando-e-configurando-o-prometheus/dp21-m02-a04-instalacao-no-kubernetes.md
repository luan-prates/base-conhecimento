---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Prometheus & Grafana"
modulo: "Instalando e Configurando o Prometheus"
aula: 4
titulo: "Instalação no Kubernetes"
duracao: "11:32"
status: transcrita
conteudo_id: 1299
video_id: "ffe1df71-3b07-4209-98c4-9654c026545f"
temas: []
---

# Instalação no Kubernetes

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Prometheus & Grafana](../dp21-prometheus-grafana.md) › [Instalando e Configurando o Prometheus](dp21-m02-instalando-e-configurando-o-prometheus.md)

← [Configuração do Prometheus](../m02-instalando-e-configurando-o-prometheus/dp21-m02-a03-configuracao-do-prometheus.md) · [Configurando Aplicação no Kubernetes](../m02-instalando-e-configurando-o-prometheus/dp21-m02-a05-configurando-aplicacao-no-kubernetes.md) →

## Conteúdo

##### Chart

[https://artifacthub.io/packages/helm/prometheus-community/prometheus](https://artifacthub.io/packages/helm/prometheus-community/prometheus)

##### Instalação básica

```
helm install prometheus oci://ghcr.io/prometheus-community/charts/prometheus --namespace monitoramento
```

##### Values.yaml

```
server:
  service:
    type: LoadBalancer

alertmanager:
  enabled: false

prometheus-node-exporter:
  enabled: false

prometheus-pushgateway:
  enabled: false
```

##### Instalação com Values

```
helm upgrade prometheus oci://ghcr.io/prometheus-community/charts/prometheus --values values.yaml --namespace monitoramento --install
```

## Transcrição

**[00:00]** Agora, você já sabe como fazer a instalação do Prometheus no ambiente Docker, utilizando o Docker Compose e também a estrutura de configuração base do Prometheus. Mas você não vai executar só com o Docker do Prometheus. Principalmente quando a gente fala em ambiente de produção, no ambiente de alta escala, quando a gente fala em aplicações de grande porte, eu vou colocar esse cara para rodar provavelmente num cluster Então, agora, vamos ver como fazer essa instalação inicial do Prometheus no Kubernetes. Aqui, esse capítulo tem como objetivo fazer uma instalação base. Então, o que eu vou mostrar aqui agora, eu ainda não recomendo que você faça no ambiente de produção, porque aqui a gente está dando os primeiros passos. Mais na frente, na evolução aqui do curso, vai ter um capítulo dedicado a Prometheus com Kubernetes. Então, lá vai ter mais informações sobre ambiente de produção. Aqui é mais para fazer um setup inicial. Fechado? Então vamos lá. Para fazer a instalação no Kubernetes, nós vamos utilizar aqui um recurso que é amplamente utilizado nas empresas que é o uso do Helm, o gerenciador de pacotes para instalação de aplicações no Kubernetes. Então, o primeiro requisito para você fazer a instalação do Prometheus no Kubernetes, é claro, primeiro você tem que ter um cluster Kubernetes. Eu tenho aqui, executando o kubectl get nodes, eu tenho aqui

**[01:41]** um Cluster Kubernetes que eu criei na DigitalOcean. Você pode criar na AWS, no Azure, no Google, local, não tem problema. Qualquer Cluster Kubernetes vai funcionar. Então, você precisa ter o Cluster Kubernetes e também ter aqui o Helm. Aqui o objetivo não é entrar a fundo no Helm, é mostrar como fazer o setup com ele. Tem também o nosso curso de Helm disponível, é só você conferir lá, ok? Então, vamos lá. Para começar, deixa eu vir aqui e vou abrir aqui o VS Code, apesar que eu não vou utilizar aqui agora. A primeira coisa que eu vou ter que fazer aqui é utilizar um chart para a instalação do Prometheus. O chart é como se fosse um pacote, na verdade é um template para fazer a instalação, mas é como se fosse o pacote que você vai instalar ali no Kubernetes. Aí você tem o repositório que tem o chart e tudo mais.

**[02:37]** o que eu vou utilizar o chart que eu vou utilizar ele está disponível aqui no Artifact Hub que é um hub é um concentrador de charts e repositórios aqui que você pode utilizar aqui para buscar você pode utilizar que o Artifact para buscar charts de diversas finalidades diferentes então aqui ó se você vir aqui Prometheus você vai ver que tem aqui ó diversos de Prometheus no caso vou utilizar esse aqui que é o Prometheus Community então eu vou abrir aqui e vou fazer a instalação utilizando esse cara E aí aqui ó, ele já tem ó, um setup inicial, um comando de instalação inicial com o endereço aqui do chat, seguindo aqui o padrão do OpenContainerInitiative, o CI. E aí eu posso pegar esse cara aqui, esse comando de instalação e fazer aqui a instalação deixa eu pegar ele aqui ó vou botar ele aqui colocar aqui ó Prometheus certo e fazer aqui a instalação é claro que eu poderia criar aqui um namespace para poder colocar aqui o Prometheus separado e tudo mais inclusive uma boa prática vamos fazer isso vou Vou botar aqui o namespace, monitoramento e aí eu vou colocar aqui create namespace para ele criar caso ainda não tenha criado. Beleza? Vou copiar aqui e aí eu vou colar aqui o comando.

**[04:07]** Esse setup aqui vai ser um setup default e muito mais completo, porque no Docker a gente só instalou o Prometheus Server. Aqui você vai ver que ele vai instalar muito mais componentes aqui do Prometheus. Beleza, ele fez a instalação. E aí agora se eu vir aqui, o vctr get-all-n monitoramento, você vai ver que ele vai instalar vários componentes. Então, você vê aqui, ele instala o alert manager, ele instala o node exporter, ou seja, ele instala em cada nó do meu cluster kubernetes um exporter para coletar as métricas do meu node, do meu nó do cluster kubernetes. e o Prometheus vai coletar aqui o Push Gateway, ele também vai fazer a instalação e aqui o Prometheus Server e aí aqui os Endpoints, os services que vai expor aqui cada um dos serviços, ele expõe aqui o Wallet Manager o NodeExporter, aqui o PunchGateway e o Prometheus Server. Então, para eu acessar o meu Prometheus, eu posso vir aqui e acessar via service. Só que aqui no caso, eu estou trabalhando com service do tipo Cluster IP. E por que isso? Porque eu fiz a instalação padrão aqui do Prometheus no meu ambiente Kubernetes. Para eu fazer aqui uma otimização no setup, na minha configuração, eu vou utilizar o recurso do chart que é o Values. E aí aqui na própria documentação do Artifact Hub, você tem aqui um esquema com toda a configuração que você pode fazer do Prometheus. Aqui,

**[05:49]** Tudo isso aqui são parâmetros que você pode configurar. De novo, vai ter um capítulo só sobre o Prometheus no Kubernetes e a gente vai entrar aqui mais a fundo. Mas você pode olhar aqui também na documentação, você pode pegar aqui esse Vellus e explorar o que você pode fazer aqui para otimizar. eu vou pegar aqui um Values bem simples para mostrar aqui algumas configurações básicas então aqui ó eu vou adicionar um Values.yml e aí eu vou adicionar aqui essas configurações básicas se eu vir aqui na documentação e procurar nesse esquema server.service eu posso ver aqui ó as configurações que eu fiz ali ó por exemplo service type ele vai mostrar o tipo de serviço que eu vou definir aí no caso aqui o default é o cluster IP então aqui eu vou ter essas informações Certo? E aí aqui eu posso botar o tipo de serviço que eu quiser. Outro ponto importante é em relação aos serviços que eu posso habilitar ou desabilitar. Então, por exemplo, o Alert Manager, eu posso deixar ele habilitado ou desabilitado. Então, se eu colocar aqui como false, ele vai deixar desabilitado o Alert Manager. Ele vai remover o Alert Manager que tem aqui.

**[07:14]** ele vai tirar esse alert manager. A mesma coisa para o Node exporter e também para o PostGateway. Eu acho que inclusive não está correto aqui, deixa eu pegar aqui, meu template não está correto. E esse template vai estar disponível aí para vocês aí para vocês fazerem esse setup. Então por exemplo, deixa eu ver aqui, Node Node, aqui ó, NodeExporter, faz certo que dá certo, deixa eu copiar aqui, cadê, Prometheus NodeExporter, então aqui, deixa eu acertar, Prometheus NodeExporter, e aqui eu acho também é Prometheus PushGateway, cadê, é PushGateway, aqui ó, Prometheus PushGateway, então aqui eu consigo fazer essa configuração. Vou colocar aqui porque depois eu vou disponibilizar para vocês. Então aqui eu posso, por exemplo, executar aqui ao invés do install, eu vou executar aqui para fazer uma atualização, eu vou botar aqui o upgrade e aí ele vai atualizar essa minha instalação.

**[08:24]** Vamos ver aqui o que ele vai fazer. Ele vai fazer aqui todo o processo de atualização desse meu setup, que aqui no caso eu estou alterando o service para load balancing e eu estou desabilitando esses outros serviços que agora eu não vou utilizar. Se eu vir aqui agora, cubectl get all, você vai ver que eu tenho menos serviço rodando. Opa, menos N monitoramento. Cadê? Aqui ó, o Alert Manager, ele ainda tá rodando aqui o Alert Manager, né? Vamos fazer o seguinte, deixa eu desinstalar aqui, vamos lá. Ah, putz, faz certo dá certo, né? Eu botei aqui, mas eu não botei o Values pra ele pegar aqui o Values.yml. Eu não tinha passado aqui o Values, ele não ia pegar de jeito nenhum. E eu achando que, putz, eu não tava querendo desinstalar. Vamos ver se vai funcionar.

**[09:15]** Faz certo, dá certo, né? Então, beleza. Aqui ó, vamos lá, cubectl, getall, vou botar aqui o "-nmonitoramento", e aí vamos ver, agora tem que funcionar. Olha lá, agora ele funcionou. Faz certo, dá certo, né cara? Essa regra é sagrada. Então aqui eu posso remover os componentes da arquitetura do Prometheus que eu não vou utilizar, certo? E você vê que, cara, ele vai fazer aqui o setup daqueles elementos que a gente viu anteriormente, eu posso mudar aqui para True, ok? Vamos lá, e aí posso atualizar aqui de novo, e aí ele vai fazer a instalação. Depois eu vou botar esses comandos, vai estar tudo aí embaixo também, vai estar disponível aí, para vocês darem uma olhada. Então aqui, ele atualizou, vamos lá, vamos fazer aqui a atualização, e aí, beleza. Então agora, get all, menos n, monitoramento.

**[10:11]** certo a beleza já tá aqui com tudo habilitado e aí agora aqui ó no meu serviço do prometeu serve eu posso vir aqui e eu posso acessar o prometeu vamos lá botar aqui o ip e a lá beleza a eu já tô acessando aqui o prometeu E se você reparar aqui na parte de Target Health, ele já faz a configuração para mim, do Prometheus YAML, já fazendo a captura dos principais endpoints do Kubernetes. aqui, pegando o Kubernetes nodes, pegando aqui os pods, no caso aqui está pegando o Signum, que é o container network, tem aqui também do service endpoints e por aí vai. Depois já disse, a gente vai depois visualizar isso aqui com muito mais informações. Ele está dando erro aqui no PostGator, mas não tem problema. Agora não é importante, depois a gente, quando for montar o setup completo, a gente vê esse detalhe.

**[11:17]** Mas o importante é que o setup básico está funcionando. Falta agora o quê? Fazer o deploy da minha aplicação e fazer a coleta das métricas da minha aplicação. Vamos fazer isso no próximo vídeo.

---

← [Configuração do Prometheus](../m02-instalando-e-configurando-o-prometheus/dp21-m02-a03-configuracao-do-prometheus.md) · [Configurando Aplicação no Kubernetes](../m02-instalando-e-configurando-o-prometheus/dp21-m02-a05-configurando-aplicacao-no-kubernetes.md) →
