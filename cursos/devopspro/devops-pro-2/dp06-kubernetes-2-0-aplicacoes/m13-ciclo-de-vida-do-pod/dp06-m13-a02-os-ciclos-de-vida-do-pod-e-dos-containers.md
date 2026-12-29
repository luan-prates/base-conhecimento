---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Ciclo de Vida do Pod"
aula: 2
titulo: "Os Ciclos de vida do Pod e dos Containers"
duracao: "12:23"
status: transcrita
conteudo_id: 796
video_id: "76be0cf2-9cbf-43fd-8771-db4cc8416cdd"
temas: []
---

# Os Ciclos de vida do Pod e dos Containers

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Ciclo de Vida do Pod](dp06-m13-ciclo-de-vida-do-pod.md)

← [Introdução](../m13-ciclo-de-vida-do-pod/dp06-m13-a01-introducao.md) · [Signal SIGTERM e Signal SIGKILL - Introdução](../m13-ciclo-de-vida-do-pod/dp06-m13-a03-signal-sigterm-e-signal-sigkill-introducao.md) →

## Conteúdo

Link para a documentação:

https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/

## Transcrição

**[00:00]** Antes da gente falar aqui mais sobre o ciclo de vida do pod, entender como são os ciclos de vida também dos containers e também os status que o seu pod ou seu container pode ter, vamos revisar um pouquinho aqui em relação a qual o processo de criação de um pod dentro do Cluster Kubernetes. Esses aqui são os elementos que estão envolvidos, os principais, e vamos entender aqui o fluxo. Eu já falei um pouquinho lá quando disse sobre arquitetura do Kubernetes, mas vamos revisar aqui. Tudo começa quando eu, o usuário, vou solicitar a criação de um deployment, de outros objetos que a gente vai ver aqui ainda ou até de um pod, de um naked pod, mas envolve a criação ali de um pod no cluster Kubernetes.

**[00:46]** Essa requisição vai ser feita lá pelo API server, onde eu vou solicitar ali a criação. O API server vai receber essa requisição, vai enviar isso para o scheduler, que vai analisar qual é a especificação desse pod, quais são os requisitos, consumo de memória, consumo de CPU, resource request, resource limit, outros elementos também que a gente ainda vai ver aqui no curso e vai especificar em qual pod que eu vou executar esse meu, essa minha, esse pod que foi requisitado. Em qual worker node eu vou processar e criar esse cara? Vamos dizer que ele vai criar aqui nesse primeiro.

**[01:32]** Ele vai retornar isso para o API server. O API server vai armazenar as informações no ETCD. E o API server vai se comunicar com o Kubelet do Worker Node e o Kubelet vai fazer aqui a execução com o Container Runtime. Fazendo a comunicação com o Container Runtime e ele vai ficar verificando ali como é que está a execução desse pod e sempre notificar aqui o API Server. O fluxo é mais ou menos esse aqui. Tudo isso acontece quando você solicita a criação do seu pod. E em cada fase de criação do seu pod, você vai ter algumas fases, você vai ter alguns momentos e também alguns status.

**[02:19]** Então, para a gente ver aqui como exemplo, eu vou fazer o seguinte, a gente já fez isso aqui algumas vezes, mas eu tenho aqui um cluster Kubernetes, certo? Ele está rodando aqui local, é um cluster que eu criei com K3D, mas vai funcionar também com qualquer um. E eu tenho aqui um manifesto do Kubernetes aqui, simplesmente com o Nginx. Nada mais do que isso, porque o que a gente vai fazer aqui isso aqui já atende esse manifesto de qualquer forma vai estar embaixo na plataforma para você pegar ele e executar e também eu vou fazer o seguinte eu vou executar aqui kubectl apply-f endnex certo vou criar aqui o meu pod se eu vir aqui eu vou falei o seguinte vou fazer melhor é como ctr de it ver aqui de it é menos f em diné fazer aqui de novo e eu vou executar que o apai novamente mas eu vou fazer o seguinte eu vou usar aqui o ótimo certo pra o pa botar aqui o watch pra poder a gente ver a coisa que ia acontecendo, ó, ctrl get pod, vou executar aqui, o que que vai acontecer, ó, você vê que ele tá aqui, ó, o status create container, ele tá ali mostrando o processo de criação aqui do meu pod você vê que ele foi do create container e foi direto pro rani se eu pegar aqui agora esse meu pode na cubicetl get pode e pegar que o nome dele na indynex e para lá que está aqui e executar o cubicetl describe pode e dá

**[04:01]** uma olhada aqui ó no describe ele também me dá aqui alguns eventos que aconteceram justamente todo o processo você vê que aqui ó ele mostra o esquerdula ele mostra aqui o cuba de né quem é que tá sendo responsável por esse processo a casa diz aqui o esquerdula ele diz aqui tudo que tá acontecendo aqui no processo. E conforme o pod vai evoluindo aqui na criação, eu tenho os status que podem acontecer aqui com o meu pod. Quando eu executo aqui o kubectl get pod, eu tenho aqui esses status que é importantíssimo você saber o que está acontecendo. Então, a gente vai ver aqui primeiro os status, depois o que acontece com o container e depois as conditions.

**[04:51]** O que pode estar também em relação a status do pod. As condições do pod. A primeira coisa aqui é o status. O status me diz qual é o estado atual desse meu pod. O que está acontecendo com o meu pod nesse exato momento? Aqui ele está em running. Em running quer dizer que o pod já foi vinculado no nó. E todos os containers dele já foram criados. Pelo menos um deles já foi criado e ainda está em execução. Caso eu tenha aqui mais de um container dentro do meu pod. É sempre legal você verificar aqui, quantos containers você tem sendo criados aqui dentro do pod e quantos estão em ready, quantos estão prontos. Você verificar isso aqui, você vai ver a saúde de execução do seu pod.

**[05:39]** Aqui no restart, você vai ver sempre a quantidade de vezes que o container foi restartado e a gente já sabe que isso acontece principalmente quando a gente trabalha com o Livreness Probe e acontece algum erro ali no container, ele é restartado. Ou caso o container tenha sido encerrado e você esteja lá com ele em Always On, ele vai ser restartado também. Então, é importante você entender essa mecânica. Mas aqui no status, a gente já viu aqui o Running, a gente já viu aqui o Container Creating, mas eu tenho alguns outros estados aqui, outros status que podem acontecer no meu ciclo de vida aqui no meu pod. A primeira coisa que pode acontecer é o meu pod aqui, ele está em pending, ele está pendente de criação.

**[06:30]** Isso acontece muito quando eu não tenho um worker node que atenda os requisitos para criar esse pod. A gente já viu isso quando nós falamos lá sobre o resource request, sobre o resource limit, quando eu especifiquei um resource request para o meu pod e nenhum worker node tinha capacidade computacional para executar esse cara. Então, o meu pod sempre vai entrar em pending quando o scheduler recebe aqui uma especificação para criar um pod e nenhum nenhum worker Node ele vai atender os requisitos então ele vai ser aceito ali pelo kubernetes certo só que ele não vai ser executado e não vai ser criado até que algum worker node atenda esse requisito ali, certo?

**[07:27]** Um outro ponto também muito importante que ele entra em pending é quando você está baixando ali a imagem. Quando você está ali baixando a imagem do container, ele vai ficar ali em pendente, porque ele ainda está fazendo o processo de baixar a imagem. Depois ele vai fazer a criação do container e por aí vai. Depois eu tenho o momento em que o pod é encerrado com sucesso. O meu pod executa todos os processos, os containers que estavam sendo executados. E ele é encerrado. sendo executados e ele é encerrado. Aí ele entra em Completed. A gente vai ver o status Completed mais a fundo quando a gente estiver falando sobre Job e Cron Job, que são um dos próximos tópicos.

**[08:13]** Aí você vai entender melhor essa execução dos containers em Success. Eu tenho o Faded, que é no caso onde o meu processo retorna com erro, quando ele dá um Exit retornando um código diferente de zero. No meu processo retorna com erro, quando ele dá um exit retornando um código diferente de zero, no success ele retorna zero, no fail ele não retorna zero. E eu tenho o unknown, que aconteceu alguma falha, algum problema aqui, mas não foi identificado o que aconteceu. Esses são os possíveis status que você pode ter aqui no seu pod, alguns dos status que você pode ter aqui, certo? É importante o seguinte também, eu vou deixar aqui embaixo na plataforma a tabela com esses status e também a documentação referente lá no Kubernetes que fala sobre isso. É importante você também depois dar uma olhada, ok?

**[09:06]** Além disso, eu tenho os status dos meus containers. Os meus containers podem estar em um status de rating, quando ele está esperando para ser executado, nesse processo justamente de puxar a imagem para poder ser executado. Eu tenho o running e o terminated. Esses são os status dos containers. O running está em execução e o terminated está ali já encerrado. Para verificar o estado aqui do container, você pode vir aqui, o kubectl get pod, pegar aqui o nome do pode e verificar no describe cubctl describe pode verificar aqui ó aqui em cima onde eu tenho a definição do container eu tenho aqui o state e aí eu vou ter o wait onde ele tá aguardando para ser criado normalmente quando ele tá nesse processo de pull da imagem por aí vai eu tenho também aqui é running, que é quando ele está em execução.

**[10:07]** E eu tenho aqui o terminated, que é quando ele foi encerrado. Novamente, quando a gente fala sobre job, e como é um job é onde esse cara vai ser realmente alterado, ele vai entrar em terminated, certo? Então, aqui eu vejo as informações do meu container agora os pod conditions são as condições que o meu pod se encontra e eu consigo ver melhor é aqui também na especificação mas eu vejo melhor aqui quando eu pego o meu pod o nome do meu pod e faz o seguinte executa aqui com o kubectl get pod e eu passo aqui menos o yaml. Aí, quando eu quero verificar aqui o yaml, eu tenho aqui os status, aí eu consigo ver as conditions. E aí eu tenho quando ele é inicializado, quando ele está passando pelo processo de inicialização, ele está começando a inicializar os containers eu tenho quando ele está pronto que é o ready certo quando eu tenho quando o meu container está pronto para ser executado e está apto a atender as solicitações do container quando eu tenho aqui o container ready quando ele está aqui já com os containers prontos em execução eu tenho aqui o podscheduled quando ele foi atribu os containers prontos em execução.

**[11:28]** Eu tenho aqui o pod scheduled, quando ele foi atribuído a um nó. E eu tenho o pod ready to start container, que é quando ele está pronto para estartar o container. De novo, todos esses status, todas essas informações, eu vou colocar as tabelas aí embaixo junto com o link da documentação. Aqui é para você entender os estados e todo o ciclo de vida que pode ter os pods e os containers. Aqui embaixo também, ele aparece as informações aqui dos meus containers. Essa parte de status aqui do manifesto ajuda bastante você entender o que está acontecendo aqui com os pods, certo? Então agora que você entendeu aqui esses status, entendeu os containers, vamos seguir aqui para falar sobre como eu consigo gerenciar e interceptar o ciclo de vida e entender como o processo é executado no container e como eu faço para encerrar.

---

← [Introdução](../m13-ciclo-de-vida-do-pod/dp06-m13-a01-introducao.md) · [Signal SIGTERM e Signal SIGKILL - Introdução](../m13-ciclo-de-vida-do-pod/dp06-m13-a03-signal-sigterm-e-signal-sigkill-introducao.md) →
