---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Outras Formas de Deploy"
aula: 3
titulo: "DaemonSet - Prática"
duracao: "13:16"
status: transcrita
conteudo_id: 812
video_id: "585fafb5-b227-42bd-ac6a-23b58b3413e6"
temas: []
---

# DaemonSet - Prática

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Outras Formas de Deploy](dp06-m14-outras-formas-de-deploy.md)

← [DaemonSet - Introdução](../m14-outras-formas-de-deploy/dp06-m14-a02-daemonset-introducao.md) · [Job - Introdução](../m14-outras-formas-de-deploy/dp06-m14-a04-job-introducao.md) →

## Conteúdo

Manifesto do Node Exporter

```yaml
apiVersion: apps/v1
kind: DaemonSet
metadata:
  name: prometheus-node-exporter
spec:
  selector:
    matchLabels:
      app: prometheus-node-exporter
  template:
    metadata:
      labels:
        app: prometheus-node-exporter
    spec:
      containers:
      - name: node-exporter
        image: prom/node-exporter:v1.7.0
        ports:
        - containerPort: 9100
          protocol: TCP
        volumeMounts:
        - name: proc
          mountPath: /host/proc
          readOnly: true
        - name: sys
          mountPath: /host/sys
          readOnly: true
        - name: root
          mountPath: /rootfs
          readOnly: true
      volumes:
      - name: proc
        hostPath:
          path: /proc
      - name: sys
        hostPath:
          path: /sys
      - name: root
        hostPath:
          path: /
```

## Transcrição

**[00:00]** Bom, show de bola. Então vamos aqui para o nosso exemplo prático do Demon Set no Kubernetes. Aqui eu vou utilizar o Xporter do Prometheus que vai coletar as métricas de cada nó do cluster Kubernetes e enviaria para o Prometheus, que no caso aqui eu não tenho o Prometheus, aqui o foco vai ser realmente o Xporter, que vai simplesmente coletar as métricas e a gente vai visualizar. Eu não vou explicar muito aqui sobre o Xporter, o Prometheus, porque não é o foco aqui. O foco é o Kubernetes. Lá no nosso curso de Prometheus, eu explico mais no detalhe como fazer isso, inclusive no Cluster Kubernetes. Mas aqui vai servir para você ter uma ideia do porquê utilizar o Demononset. Eu estou utilizando aqui um cluster Kubernetes criado na DigitalOcean, simplesmente porque eu quero aumentar e diminuir o número de nós aqui do cluster dinamicamente para você ver a criação dos pods aqui na prática.

**[01:00]** Mas você pode montar o seu ambiente local sem problema nenhum vai funcionar da mesma forma certo então aqui eu também tenho o meu borde na do da digital ocean a gente vai trocar aqui aumentar os worker nodes daqui a pouquinho mas vamos lá é a primeiro passo aqui vai ser criar o da mão 7 que vai fazer aqui o deploy do processo do exporter no cluster então vou vir aqui e vou botar aqui é exporter prometeu ponto e amo certo vou botar aqui opa prometeu. E amo lembrando que o manifesto é o arquivo yaml, que é a estrutura, não vai ser muito diferente do deploy, só vou mudar aqui alguns parâmetros. Então, aqui, no caso, eu vou botar o API version, certo?

**[01:58]** Vou botar aqui, API version apps v1. Novamente, se você quiser ver qual é o API version apps v1, novamente se você quiser ver qual é o API version é só ir lá, kubectl api resources e você consegue visualizar, mas como o da mon set, assim como o deployment já está em versão final esse cara não vai mudar nas próximas versões, beleza? então, API version apps barra v1 kind, eu vou colocar aqui o daimon7 Que é como ele escreve, mas na verdade é o daimon7 E é importante, presta atenção aqui O D e o S são maiúsculos É comum a galera errar assim Colocando o S como minúsculo, não faça isso, bota aqui Dimonset com S maiúsculo também, metadata colocar aqui o nome, e aí eu vou botar aqui Prometheus Node Exporter, certo? Dessa forma aqui, e aqui eu vou colocar o spec.

**[03:06]** Você vê que a estrutura inicial é basicamente a mesma de qualquer objeto que a gente já criou no Kubernetes. Agora, o que eu vou fazer? Eu vou botar toda a especificação do da mon set. E ele funciona parecido aqui com o deployment. Eu vou colocar aqui o selector baseado no match labels, certo? E aí eu vou colocar aqui o app como... Eu vou até copiar aqui para eu meter os nodes exporter, certo? Da mesma forma. E agora eu tenho que definir também o template que vai ser aqui o template do meu pod certo então aqui vai ter a mesma estrutura metadata é igualzinho a gente fez com o deployment aqui vou ter que copiar aqui também certo aqui ó dessa forma e a metadata faz certo dá certo né labels e aí sim eu coloco aqui o elemento chave valor, a definição aqui da minha label.

**[04:13]** E aqui, junto com o metadata, eu vou colocar o spec, que é a especificação aqui do meu pod. Eu vou montar aqui o template do meu pod e colocar aqui os containers. No caso aqui eu vou colocar um container só, que vai ser o meu Prometheus Node Exporter. Vou colocar aqui o mesmo nome, Prometheus Node Exporter. Vou botar aqui Node Exporter. A imagem eu vou definir aqui também como o prom barra a no hoje é exporter certo eu vou colocar aqui ver um ponto 7.0 eu vou deixar aqui até seguindo as boas práticas de versionamento da imagem para poder garantir que vai estar sempre funcionando não importa a atualização que o prometeu tenha esse exemplo vai sempre funcionar e aqui eu vou definir as portas de acesso na em como o export ele é um processo que coleta as métricas do meu nome e expõe uma porta http aqui para o prometeu coletar ele vai utilizar aqui uma porta http e aí eu vou colocar aqui na a definição container porte porta 80 não é a porta 9100 na força do hábito né de colocar a porta 8080 é mais faz certo que dá certo container porte na aqui eu vou botar o protocolo na TCP poderia não colocar porque já é o padrão e agora tem um detalhe como o prometeu aqui o Node

**[05:57]** exporter ele vai coletar as métricas do meu nó eu vou mapear alguns volumes aqui que ele vai utilizar para coletar essas métricas em cada nó do cluster. Então, aqui também é importante você ver que todo o template do pod que eu faço no deployment, todos os recursos eu vou poder utilizar aqui também. Eu posso mapear volume, eu posso colocar liveness probe, eu posso colocar redness, tudo, tudo que a gente viu de estrutura do pod, você pode definir aqui também, certo? Você só não vai colocar ali, talvez, o selector, né? Porque você vai colocar pra rodar em todos os nós do cluster, mas você pode definir todos que tem ali rodando num worker node específico e aqui a gente vai colocar as definições de volume a única coisa que eu não coloquei aqui na é a quantidade de réplicas porque porque eu não vou colocar no meio de réplicas que as réplicas vão ser definidos pela quantidade de worker nodes. Então, agora eu vou pegar aqui o volume mounts.

**[07:08]** Deixa eu pegar aqui. Volume mounts. Eu vou fazer o seguinte. Aqui, eu vou pegar a minha colinha que eu tenho aqui. Esse arquivo vai estar aí embaixo na plataforma, para vocês verem a estrutura. Para eu não errar aqui a estrutura de mapeamento. Então, vou colocar aqui certinho, para garantir que não vai ter erro. Então, aqui eu tenho o mapeamento dos volumes e os volumes criados aqui, da mesma forma que a gente fez no capítulo de volume. Então, aqui eu basicamente criei o meu DemonSet, defini aqui a estrutura do DemonSet e o template do meu pod. Agora, eu vou fazer o seguinte, eu vou vir aqui, kubectl, kubectl, get pod, para ver que não tem nada aqui rodando, e vou executar aqui o apply.

**[08:09]** pode para ver que não tem nada aqui rodando e vou executar aqui o apply, kubectl apply-f no caso é o xporter prometeus ele vai criar aqui para mim agora se eu vir aqui ó kubectl get pod olha lá eu tenho três pods rodando por quê porque eu tenho aqui né três nós no meu cluster. Três nós, aqui eu tenho três pods. Se eu vir aqui, CREA, CUBE CTL, GET POD, menos o WIDE, você vai ver que cada um vai estar em um worker node diferente. Eu vou estar aqui rodando em worker nodes diferentes, 4B, 4R e 4W. Se eu vir aqui agora, Kubectl get pod, eu consigo pegar aqui o nome do meu pod Barra A porta 9100 9100 Se eu executar aqui Olha lá, já faz o mapeamento Eu vou abrir aqui Localhost 9100 E a gente vai ver aqui Aqui, ó O exporter funcionando Onde eu tenho aqui as métricas Que o Prometheus vai coletar Eu não vou aprofundar aqui, como eu disse Mas a gente conseguiu Criar aqui um exemplo de dimon set Agora vamos ver esse cara Funcionando aqui na prática Eu vou fazer o seguinte, eu vou executar aqui um watch Na kubectl get pods, deixa eu ver aqui,

**[09:51]** get pods, e aí eu vou rodar ele aqui infinitamente. E aí, deixa só ele estabilizar aqui, já foi. E agora eu vou fazer o seguinte, eu vouizar aqui, já foi e agora eu vou fazer o seguinte eu vou vir aqui deixa eu aumentar aqui a quantidade de nós, eu vou vir aqui view resource details vou vir aqui em resize alt scale pra aumentar aqui a quantidade de nós, eu vou aumentar agora pra 6, certo? e aqui eu vou salvar e aí, vou vir aqui agora, eu defini que Eu vou aumentar agora para 6. Certo? E aqui eu vou salvar. E aí, vou ver aqui. Agora, eu defini que o meu Cluster Kubernetes vai ter aqui, na verdade, 6 nós. Aqui, olha. Ele está criando aqui. Leva um tempo.

**[10:39]** Mas daqui a pouquinho você vai ver aqui eles aparecendo. Vou até fazer o seguinte. Eu vou limpar aqui. E eu vou botar o get pods, get nodes para ele listar não só os pods mas também os nodes então eu vou fazer o seguinte eu vou botar aqui só o monitor e vou acelerar aqui para o momento em que ele vai fazer essa alteração vai adicionar aqui e vai ver aqui você vai ver aqui e criando Aqui, olha só que maneiro.

**[11:37]** Ele fez aqui o processo, eu criei aqui os worker nodes, deixa eu diminuir aqui um pouquinho. Aqui, ele criou os worker nodes e ele criou aqui o pod também, os pods para cada worker node. Agora, eu vou fazer aqui o processo inverso. Eu vou vir aqui no meu gerenciador aqui da Digital Ocean e eu vou diminuir agora. Você vai ver o processo acontecendo agora, diminuindo. Vou botar aqui 3 de novo e aí eu vou colocar aqui. Deixa eu ver se ele já está começando a fazer. Beleza, já botei. Agora vou botar aqui o monitor de novo e você vai ver o processo acontecendo.

**[12:23]** Aqui, ele já começou o processo de remoção dos nós na que já botou pra é desabilitar o processo de esquerda e ou seja e não recebe mais nada é esses nós e depois eles vão sair e os podes aqui vão ser eliminados também aqui ó foi eliminado já tá aqui ó já removeu daqui a pouquinho eles vão sumir aqui do... Os pods vão sumir aqui do cluster. Aqui, ó, acabou de sumir. Então, ele foi lá e diminuiu aqui a quantidade de pods, porque eu diminui aqui o nodes também. Então, eu espero que tenha ficado claro aqui o funcionamento. Ele é bem simples, né? O funcionamento ele é bem simples o funcionamento do mon set então a quantidade de nós vão ser a quantidade de podes que você vai ter ali do processo bem diferente do que acontece com o deployment

---

← [DaemonSet - Introdução](../m14-outras-formas-de-deploy/dp06-m14-a02-daemonset-introducao.md) · [Job - Introdução](../m14-outras-formas-de-deploy/dp06-m14-a04-job-introducao.md) →
