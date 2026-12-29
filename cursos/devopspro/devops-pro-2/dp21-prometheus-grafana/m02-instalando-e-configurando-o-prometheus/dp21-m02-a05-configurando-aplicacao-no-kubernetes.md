---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Prometheus & Grafana"
modulo: "Instalando e Configurando o Prometheus"
aula: 5
titulo: "Configurando Aplicação no Kubernetes"
duracao: "07:35"
status: transcrita
conteudo_id: 1300
video_id: "363aae05-757b-44ef-91f6-9907ff7aaafd"
temas: []
---

# Configurando Aplicação no Kubernetes

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Prometheus & Grafana](../dp21-prometheus-grafana.md) › [Instalando e Configurando o Prometheus](dp21-m02-instalando-e-configurando-o-prometheus.md)

← [Instalação no Kubernetes](../m02-instalando-e-configurando-o-prometheus/dp21-m02-a04-instalacao-no-kubernetes.md) · [Introdução](../m03-coleta-de-metricas-na-pratica/dp21-m03-a01-introducao.md) →

## Conteúdo

##### Deployment.yaml

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: conversao-temperatura
  labels:
    app: conversao-temperatura
spec:
  replicas: 1
  selector:
    matchLabels:
      app: conversao-temperatura
  template:
    metadata:
      labels:
        app: conversao-temperatura
    spec:
      containers:
      - name: conversao-temperatura
        image: fabricioveronez/conversao-temperatura:v1
        ports:
        - containerPort: 8080
---
apiVersion: v1
kind: Service
metadata:
  name: conversao-temperatura-service
  labels:
    app: conversao-temperatura
spec:
  selector:
    app: conversao-temperatura
  ports:
    - protocol: TCP
      port: 8080
      targetPort: 8080
      nodePort: 30000
  type: LoadBalancer
```

##### Adicionando o monitoramento

```
annotations:
  prometheus.io/scrape: "true"
  prometheus.io/port: "8080"
  prometheus.io/path: "/metrics"
```

## Transcrição

**[00:00]** Para começar a coletar as métricas da aplicação, eu preciso primeiro ter a aplicação rodando. No caso, a gente não tem nada. Vou ver aqui. cubectl get all eu não tenho nada aqui rodando em namespace nenhum só tem aqui no namespace default o endpoint do kubernetes e não tenho mais nada então vamos fazer aqui o deploy da aplicação do conversão temperatura mesma aplicação que a gente utilizou antes Eu vou criar aqui um deployment.yml, e eu tenho aqui já o yml pronto, que vai estar disponível aí pra você. E aí, aqui, basicão. Manifesto bem básico, que a aplicação também é bem básica. E aí, eu vou executar aqui agora, com o ctr apply-f deployment.yml. E aí, aqui, ele vai criar, vamos ver aqui agora, com o ctr, cat all eu vou ter a minha aplicação rodando ó ele tá criando aqui o endpoint mas beleza daqui a pouco ele vai exibir aqui o IP já exibiu eu posso pegar aqui o IP e aí Coloco aqui o IP e aí ele vai mostrar aqui pra mim a minha aplicação. Deixa eu até ver aqui. Aqui no caso eu tô usando a porta 8080, então boto aqui 8080. Olha lá, beleza. Tá rodando aqui a minha aplicação. Vamos dar uma olhada agora aqui no Prometheus.

**[01:27]** Já que eu estou rodando a minha aplicação, o Conversão Temperatura, e eu estou trabalhando agora aqui com o Kubernetes, a minha aplicação aqui, ela tem que aparecer, deixa eu recolher aqui, mas a minha aplicação tem que aparecer como um POD, certo? Tem que aparecer aqui como um POD sendo monitorado. E aqui, não aconteceu nada. Ele ainda está pegando aqui só o SIEM, só o Container Network. O que acontece? Fazendo a configuração como eu fiz, fazendo a criação do manifesto, ele vai fazer o deploy. Mas o Prometheus ainda não entendeu que esse pod criado precisa ser coletado as métricas. Lembra que eu falei que o Prometheus tem o recurso de Service Discovery para fazer a descoberta dos serviços que ele vai coletar ali no Kubernetes? Pois é, ele está aqui funcionando com o Service Discovery, já que ele também está pegando aqui já do SIGNL.

**[02:27]** mas eu ainda não configurei para a minha aplicação. E como é que eu faço para configurar isso para a minha aplicação? Utilizando aqui o Prometheus, a minha aplicação, no caso aqui o Pod, ele precisa ter uma annotation, ou melhor, precisa ter algumas annotations. Annotation é um elemento chave-valor que você coloca aqui no Prometheus e você adiciona metadados ao seu pod, aos seus objetos. Você pode utilizar em outros objetos também, mas aqui no pod ele é utilizado para também algumas configurações. Então aqui eu vou colocar a notation aqui no meu manifesto eu vou botar aqui ó annotations e aí eu defino prometeu os pontos aí o barra scrap true verdadeiro definiu ó você vai fazer aqui o scrap desse pod e eu vou botar aqui a porta que ele vai acessar para fazer esse scrap para fazer essa coleta bem parecido, na verdade aqui eu tô pegando as configurações de Service Discovery e definindo bem parecido aqui com o Static Config, só que aqui eu tô botando, aqui no caso ele considera o endereço é o próprio do POD, então não preciso colocar, eu tô só botando aqui que ele vai coletar e aqui no caso a porta. Eu posso também definir o e Path, colocando aqui mais uma notation que vai ser o prometheus.io barra path que no default também é matrix e aí eu não precisaria colocar, mas vou deixar aqui para você visualizar e vai tá disponível aí para você também. Então aí dessa forma Agora, eu executando com ctr apply-f deployment.yml, ele vai alterar aqui a configuração. E aí, agora, se eu vir aqui e atualizar, vamos ver o que vai acontecer. Vamos lá. Olha lá, apareceu aqui a minha aplicação. Está aqui como unknown, mas eu posso atualizar aqui de novo. E aí, aqui, ainda está aqui como unknown. Vamos lá.

**[04:36]** Ah lá, já está aqui como up agora, conversão temperatura. E aí agora o Prometheus sabe que ele vai coletar as métricas dessa minha aplicação. E o legal é que eu estou trabalhando com o Service Discovery. Então, por exemplo, se eu vir aqui e alterar a quantidade de réplicas, botar aqui 10, trabalhar com escalabilidade, trabalhar com a elasticidade aqui que eu preciso e que eu tenho como benefício no Prometheus, melhor no kubernetes o prometheus ele vai seguir aqui também então aqui ó beleza apply-f beleza aqui ó ele aumentou aqui ó configured se eu vir aqui kubectl get all ele vai mostrar aqui pra mim ó a quantidade de réplicas se eu vir aqui agora Se eu vir aqui agora, ele vai mostrar aqui a quantidade. Aqui, app, conversão, temperatura. Aqui, conversão, temperatura. Ele está pegando de todas as réplicas.

**[05:42]** aí vai mostrando aqui ó 9 de 13 e por aí vai chover aqui ó 10 de 13 depois ele vai pegar aqui 13 de 13 que a aplicação tá subindo e aí ele começa depois aqui a coletar então aqui ó 12 de 13 aqui ó opa Vamos lá, 12 de 13, cadê o 13? Ué, aqui é uma só instância, uma instância só, agora já foi lá, e tá coletando aqui de tudo. E se eu diminuir, ele vai fazer aqui a mesma coisa. Se eu botar aqui 2, por exemplo, e der aqui um apply, der aqui um apply, olha lá, ele vai configurar, e aí, se eu vir aqui agora, Olha lá, ele vai diminuindo. Aqui ainda está em 13, mas ele vai diminuindo aqui aos poucos. Daqui a pouco ele vai começar a diminuir a quantidade de répteis, vai começar a eliminar. E aí, de 13, ele vai diminuindo até ter ali, se não me engano, 5. Deixe-me alterar aqui corretamente. Deixe-me ver aqui. Está aqui em 2, beleza? Kubectl get all. Aqui, running, beleza.

**[07:00]** Deixa eu ver aqui. Agora vamos ver. Provavelmente foi o tempo. Olha lá, já está em cinco. Aí já diminuiu. Então, com o Service Discovery do Prometheus, eu tenho essa elasticidade aqui no Kubernetes, certo? Bom, então agora você já sabe como fazer pelo menos a configuração inicial do Prometheus, no Docker e no Kubernetes. Agora, como é que eu faço para exibir as métricas numa aplicação? Como é que eu faço para consultar essas métricas? Vamos ver isso agora nos próximos capítulos.

---

← [Instalação no Kubernetes](../m02-instalando-e-configurando-o-prometheus/dp21-m02-a04-instalacao-no-kubernetes.md) · [Introdução](../m03-coleta-de-metricas-na-pratica/dp21-m03-a01-introducao.md) →
