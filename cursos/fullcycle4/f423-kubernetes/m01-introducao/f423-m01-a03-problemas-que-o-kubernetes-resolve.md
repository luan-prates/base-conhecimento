---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Kubernetes"
modulo: "Introdução"
aula: 3
titulo: "Problemas que o Kubernetes resolve"
duracao: "06:09"
status: transcrita
conteudo_id: 17726
video_id: "20a6b694-8e41-4867-a2b5-64bef363c696"
temas: []
---

# Problemas que o Kubernetes resolve

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Kubernetes](../f423-kubernetes.md) › [Introdução](f423-m01-introducao.md)

← [Clássicos problemas de escala](../m01-introducao/f423-m01-a02-classicos-problemas-de-escala.md) · [Como o Kubernetes trabalha](../m01-introducao/f423-m01-a04-como-o-kubernetes-trabalha.md) →

## Transcrição

**[00:00]** Aqui eu vou listar alguns dos principais pontos que o Kubernetes ajuda a resolver. Ou seja, quem não utiliza o Kubernetes, problemas que eles enfrentam. Pensa o seguinte, você tem uma aplicação, não importa a linguagem, e você já está em um caminho legal. Ou seja, você já colocou ela dentro de um container. Mas, por algum motivo, você está rodando ela com um Docker. Então, rodando ela em um Docker Compose. Você criou um Docker Compose e tem todos os seus containers e roda essa aplicação ali. Beleza. Porém, isso te traz alguns problemas. Por quê? Esse container pode cair. Se esse container cair, você teria que ter alguma ferramenta, seja um Docker Swarm, ou alguma forma de ficar olhando ali e subir isso automaticamente, você não teria uma replicação de vários containers, enfim, então você tem vários problemas. E o Kubernetes vem para resolver justamente isso. Então, ou seja, times que não utilizam o Kubernetes em um cenário mais crítico, quais são os problemas que eles enfrentam?

**[00:55]** Eu separei aqui alguns dos principais. O primeiro. São os containers caírem. O container é efêmero, ele é feito para morrer. Então, por exemplo, tem um container que roda a minha aplicação. Então, esse container é efêmero, ele é feito para cair. Então, se ele caiu, eu preciso de alguma forma que ele suba novamente. E o Kubernetes garante isso para mim. Então, por exemplo, só dando um spoiler do que a gente vai ver. Tem um Deployment. O Deployment fala que ele vai ter dois containers. Então, se... eventualmente, um desses containers cair por qualquer motivo, ou seja, ele estava dentro de um nó e aquele nó caiu, aquela máquina onde estava aquele container caiu. Então, ele automaticamente cria um novo para substituir aquele que caiu. Então, veja que aqui é um ponto que ele gerencia automaticamente para você. Então, você simplesmente declara como é que funciona e ele se vira e mantém esses containers.

**[01:46]** A questão também de escala. Então, quando você não trabalha com banners, você tem que escalar manualmente, que é aquele conceito que eu falei na aula anterior. Atualização. Esse é um ponto também que até o Kubernetes, se você não souber gerenciar bem, vai ter problema. Então, por exemplo, tem uma atualização que eu lancei agora. Em muitos ambientes, essa atualização, quem lembra lá da FTP lá atrás, você subiu um arquivo, depois outro, e outro, e outro, isso trazia muitos problemas, porque não fazia um deploy completo. Ou quando você faz o deploy, alguns caras fazem o build da aplicação, a aplicação tem um downtime, seja pequeno ou grande. Com o Kubernetes, não. O que a gente pode fazer? Imagina, eu estou falando de containers, mas tem mais conceitos que a gente vai ver. Tem essa aplicação agora, eu tenho a atualização dela, lancei a atualização. Enquanto essa atualização não estiver 100% pronta, pronta, ou seja, estiver totalmente funcional, por exemplo, fiz um health check nela, não estiver tudo pronto, ele não mata o outro.

**[02:39]** Por exemplo, eu tenho dois pods, um pod A e um pod B. Aí eu vou subir a atualização. Então ele sobe o pod C, com essa nova atualização. Quando esse pod C está tudo ok, ele vai lá e mata, por exemplo, o pod A. De forma que eu tenho os dois pods que eu preciso, que eu declarei. E depois sobre um outro pod, quando ele estiver ok, mata aquele pod B. De forma que a gente tem os dois novos pods com uma atualização sem downtime. Tudo isso tem que ser configurado muito bem também. Certo? Dificuldade de balancear o tráfego. Então o Kubernetes ele ajuda nisso. A gente tem o load balancer, cluster IP, tem vários conceitos que a gente vai entender aqui como que a gente pode balancear. Tem conceito de HPA pra gente, enfim, tem muitos conceitos muito legais, conceitos que a gente vai ver na prática, fica tranquilo. Tem outro ponto também, a falta de padronização de ambientes, então aqui a gente pode ter uma padronização muito clara de ambiente de homologação, de sandbox, ambiente de produção, então tudo isso a gente consegue ter uma padronização muito boa, organização que a gente pode separar por namespaces, então entram questões também de segurança que a gente pode, não só pode, mas como deve aplicar aqui também.

**[03:46]** Então se a gente tem muitos serviços, ou seja, tem várias aplicações, imagina aquela máquina anterior, mas se eu rodo várias aplicações ali dentro, então a gente tem uma implicação de um problema gigantesco. Porém, com o Kubernetes a gente pode gerenciar várias aplicações sem problema algum dentro do mesmo cluster e vamos conseguir rodar de forma muito bem organizada, muito bem declarada, muito bem definida. Outra questão também, configurações e segredos espalhados. Isso é um problema gigantesco. Então a gente defende aqui nossos secrets, configurações de forma espalhada. Porém, no Kubernetes não. No Kubernetes a gente tem toda uma organização. Eu posso ter, por exemplo, um repositório único onde eu tenho todas as configurações declaradas de todas as minhas aplicações. E isso vai resolver muito bem as questões de várias configurações espalhadas e você nem sabe onde está isso.

**[04:38]** Questão também que é extremamente importante. Quando você roda ali, imagina que você tem... várias máquinas que você gerencia isso manualmente. Então você tem um problema de observabilidade. Às vezes é difícil você criar um dashboard para pegar essas várias máquinas, pegar esses vários recursos computacionais espalhados. Porém, com o Kubernetes você consegue ter recursos utilizando ferramentas inclusive gratuitas, como o Prometheus. O próprio Kubernetes tem ali alguns painéis próprios. Então tem o Prometheus, onde você consegue... pega essas métricas e depois você consegue, com o próprio Kibana, com outras ferramentas também, montar dashboards para você conseguir visualizar esses gráficos. E pontos também de recuperação de falhas, que é algo extremamente importante, que utilizando o Kubernetes a gente resolveu muito bem. Então, se por exemplo, tiver alguma falha em algum ponto de alguma aplicação, de algum container, enfim, então tudo isso eu tenho, além de observabilidade, que a gente pode trabalhar, eu tenho também Como você consegue ter mais controle sobre todos esses pontos de falha.

**[05:47]** Então o Kubernetes vem realmente para resolver Vários problemas que existem em cenários mais caóticos, Caso eu diga no sentido de ter mais tráfego, Porque o tráfego traz mais problemas também. E o Kubernetes vem e resolve muito bem quando você só trabalha com ele. Então se prepara que vem coisa bem legal de agora em diante.

---

← [Clássicos problemas de escala](../m01-introducao/f423-m01-a02-classicos-problemas-de-escala.md) · [Como o Kubernetes trabalha](../m01-introducao/f423-m01-a04-como-o-kubernetes-trabalha.md) →
