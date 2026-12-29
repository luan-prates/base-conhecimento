---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Resiliência e Alta Disponibilidade"
aula: 5
titulo: "Horizontal Pod AutoScaler - Métricas por container"
duracao: "08:02"
status: transcrita
conteudo_id: 826
video_id: "c3b101ae-1ce7-4114-8008-ccedc9c47730"
temas: []
---

# Horizontal Pod AutoScaler - Métricas por container

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Resiliência e Alta Disponibilidade](dp06-m15-resiliencia-e-alta-disponibilidade.md)

← [Horizontal Pod AutoScaler - Scale Up e Scale Down](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a04-horizontal-pod-autoscaler-scale-up-e-scale-down.md) · [Distribuição dos Pods no Kubernetes](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a06-distribuicao-dos-pods-no-kubernetes.md) →

## Conteúdo

Manifesto Inicial

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web
spec:
  replicas: 1
  selector:
    matchLabels:
      app: web
  template:
    metadata:
      labels:
        app: web
    spec:
      containers:
      - name: web
        image: fabricioveronez/simulador-do-caos
        ports:
        - containerPort: 3000
        resources:
          requests:
            cpu: 500m
            memory: 512Mi
          limits:
            cpu: 500m
            memory: 512Mi
      - name: nginx
        image: nginx
        ports:
        - containerPort: 80
        resources:
          requests:
            cpu: 500m
            memory: 512Mi
          limits:
            cpu: 500m
            memory: 512Mi
---
apiVersion: v1
kind: Service
metadata:
  name: web
spec:
  selector:
    app: web
  ports:
  - name: caos
    port: 80
    targetPort: 3000
  - name: nginx
    port: 8080
    targetPort: 80
  type: LoadBalancer
```

## Transcrição

**[00:00]** Outro ponto muito importante aqui do HPA é o seguinte, aqui na definição do horizontal pod de auto scale, eu defini a minha métrica, o meu recurso que eu vou observar aqui para escalar as minhas aplicações baseado na utilização do recurso do meu pod. Ou seja, se eu tiver mais de um container dentro do meu pod, e a gente sabe que isso pode acontecer, principalmente quando a gente trabalha com o Sidecar, o meu, o HPA, ele vai levar em consideração aqui, o meu pod como um todo, o consumo total ali dos meus containers, e pode ser que eu queira escalar numa granularidade menor, de uma forma mais refinada.

**[00:46]** Eu posso querer escalar o meu pod baseado na métrica de um container específico que está rodando dentro do meu pod. E eu posso fazer isso aqui também. Eu posso alterar a regra do HPA para ele suportar a métrica de um container específico. Vamos fazer isso aqui. Mas antes eu vou fazer o seguinte. Eu vou alterar aqui o meu pod pra ir rodar mais um container aqui, certo? Eu vou pegar aqui, vou copiar essa estrutura inicial aqui, certo? Vou colar aqui embaixo e eu vou alterar aqui pra utilizar o enginex e criar aqui mais um enginex, certo? O garganta até falhou, mas aqui eu vou tirar a 3000, vou botar aqui a porta 80, vou deixar essas métricas aqui, não tem problema nenhum e eu vou alterar aqui o meu serviço também cadê o meu certo está aqui então eu vou botar aqui o meu nem me pra web certo deixa eu desligar aqui de novo alto complete o meu gênero aqui e aqui eu vou alterar o web na porta 80 e eu vou fazer aqui o seguinte eu vou criar o enginex certo botar aqui um enginex porta 80 80 e aí eu vou botar o targetport 80 você vê como é que é legal esse recurso do do do serviço de targetport para ele redirecionar ali as portas do serviço pra dentro do meu pod e aí o que que vai acontecer? Eu vou executar aqui de novo, certo? Eu vou executar

**[02:29]** CUBCTL, apply menos F, ele vai fazer aqui a alteração, né? E eu vou executar aqui, CUBCTL, ele vai agora, ó, rodar meus dois containers dentro do pod, se eu vir aqui também CTR getall eu vou ver aqui tanto o meu pode não meu meu segundo pode aqui já rodando na com os dois containers e eu vou ter aqui na o meu service também então vou pegar aqui então agora pela porta 80 eu acesso o simulador do caos e se eu vir aqui 8080 eu acesso o NG nex beleza mas o NG nex a gente não vai mexer nele aqui não a gente só vai realmente botar ele para rodar eu vou voltar aqui para o meu vs code e eu vou fazer o seguinte aqui eu vou alterar a utilização aqui da minha métrica.

**[03:25]** Eu vou alterar aqui o metrics e vou utilizar aqui a estrutura de recurso diferente. Eu vou definir aqui o meu type para utilizar o container resource. Certo? O container resource. o container resource certo e aqui eu vou botar o container resource com todas as definições aqui de consumo do meu container que eu vou querer trabalhar então primeiro eu vou colocar aqui o nome do meu container que no caso vai ser o web, o container que eu vou mapear. Eu vou também colocar aqui o nome do recurso, que no caso vai ser CPU.

**[04:10]** E aqui o target, eu vou botar utilization, certo? Da mesma forma que eu fiz antes, e vou botar aqui o average utilization, que é a média de utilização. E aqui eu posso botar aqui o average utilization, que é a média de utilização. E aqui eu posso botar 20%. Posso copiar esse cara aqui e colocar a mesma coisa para o meu container lá do Nginx, mudando aqui só o nome. É importante você colocar aqui o nome correto do container, o nome que você colocou aqui no container dentro do seu pod, certo? Porque ele vai levar em consideração o nome, ele vai direto no nome ali do container, certo? Então, eu coloquei aqui dessa forma, vem aqui, vou aplicar, cadê aqui, ó, aqui vou aplicar cadê aqui ó ctr apply-f deployment ele vai fazer aqui a alteração certo e agora vamos executar aqui de novo watch cubi ctr get pod e também o hpa dessa forma ele vai estar aqui na o meu o meu pós aqui o meu alto esquerdo o meu hpa e olha só que maneiro olha só percebe que agora ele tem dois targets porque eu coloquei aqui o target baseado em um container e no segundo container é claro que lá atrás eu poderia colocar mais de um recurso também aqui para ele metrificar mas aqui eu tô cuidando de dois diferentes inclusive

**[05:57]** eu poderia colocar CPU e memória também no meu resource anterior mas aqui eu tô agora refinando por container o container é que é a chave aqui de verificação de consumo do meu hpa então agora que que vai acontecer eu vou aumentar aqui vou botar aqui vários eu vou aumentar aqui bastante o consumo ele vai disparar ele só vai disparar um deles se não me engano vai ser o primeiro não coloquei o primeiro foi eu coloquei aqui o primeiro ele vai disparar aqui e aí ele vai escalar enquanto o outro vai estar aqui baixinho porque eu não vai ser que vai aumentar já aumentou aqui ele vai lá começou a escalar aqui a minha aplicação já começou a criar aqui as minhas réplicas aí eu vou colocar aqui vou aumentar de novo e aí ele vai ficar aqui aumentando ela já começou a aumentar aqui as réplicas da minha aplicação só que agora baseado no container, você vê aqui aqui está 100 de 20 e aqui está 0 de 20 porque o Nginx não está tendo nenhuma alteração em relação a consumo de recursos, certo? Então é importante você saber esses recursos, o behavior como você pode alterar as suas regras de escalabilidade monitorando pelo seu container ou pelo seu pod para que você consiga refinar e colocar o HPA funcionando da melhor forma possível para cada aplicação que você está

**[07:37]** executando. Então é uma boa prática se você quer entregar soluções realmente escaláveis de grande porte e trabalhar com HPA. Então, cara, pega esse conteúdo, assiste, assiste novamente, implementa, testa, para você ver como funciona o comportamento do HPA. E é claro, é importante você fazer teste de carga para você ter as métricas, os parâmetros corretos.

---

← [Horizontal Pod AutoScaler - Scale Up e Scale Down](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a04-horizontal-pod-autoscaler-scale-up-e-scale-down.md) · [Distribuição dos Pods no Kubernetes](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a06-distribuicao-dos-pods-no-kubernetes.md) →
