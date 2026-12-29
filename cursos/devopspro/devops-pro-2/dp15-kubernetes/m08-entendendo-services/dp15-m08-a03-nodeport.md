---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Entendendo Services"
aula: 3
titulo: "NodePort"
duracao: "09:48"
status: transcrita
conteudo_id: 105
video_id: "a93798c7-605b-4bb9-a6fd-0e9e9d4060fa"
temas: []
---

# NodePort

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Entendendo Services](dp15-m08-entendendo-services.md)

← [ClusterIP](../m08-entendendo-services/dp15-m08-a02-clusterip.md) · [LoadBalancer](../m08-entendendo-services/dp15-m08-a04-loadbalancer.md) →

## Transcrição

**[00:00]** O service do tipo NodePort já gera uma comunicação externa, só que eu acesso meus pods utilizando uma porta do cluster Kubernetes. O NodePort utiliza um range de portas da 30.000 até 32.767. Então, quando eu crio um service do tipo NodePort, ele vai pegar uma porta dessas e vai fazer o bind lá com os meus pods. Simples assim. E para acessar o meu serviço, o que eu tenho que fazer? Eu vou utilizar os IPs de cada nó do meu cluster Kubernetes. Pô, Fabrício, mas e se o pod não estiver sendo executado lá dentro desse nó? Cara, não tem problema. O Kubiproxy vai fazer o direcionamento lá pra o pod mesmo que ele não esteja naquele nó. Agora vamos dar uma olhada como é que funciona o NodePort. Bom, por exemplo no NodePort eu vou utilizar aqui o mesmo deployment. Nós vamos utilizar a mesma coisa. O deployment, o pod para fazer o curl.

**[01:06]** No caso, eu fechei aqui o terminal, mas eu abro outro aqui em seguida. E nós vamos utilizar a mesma estrutura. Só que agora vamos testar também externamente. Como eu já tenho o arquivo aqui, eu vou só aplicar. Apply. Deployment. Ok. E agora eu vou criar o meu serviço do tipo node port service.reml aqui ó api version v1 no caso aqui eu já vou utilizar o autocomplete do VSCode criei aqui o meu service vou fazer aqui a mesma coisa api service aqui vai ser API, a porta é 80, target port 8080, caso aqui eu não vou colocar o protocolo TCP porque já é o padrão, o que eu vou ter que colocar aqui é o type que já não é mais o cluster IP, então eu tenho que deixar bem claro que é node port. Então simples assim coloco aqui e vou aplicar também apply service, aplicou, ctrl, get services, tá lá ó, meu tipoort E aqui, ó, aquela porta Eu falei pra você

**[02:47]** Lá do nó No caso aqui ele tá utilizando a 32351 Então, pra fazer o teste Eu tenho que dar um curl Utilizando o IP Do meu nó do Cluster Kubernetes Que é, no caso aqui, o meu multipass Vou só pegar aqui o IP E aqui eu posso executar diretamente utilizando até o docker container run porque eu vou acessar de fora para dentro cubedev io ubuntu curl http:// o ip do meu nó a porta aqui vai ser a 32351 barra deixa eu pegar aqui a url colar executo aqui ó a resposta tá aqui ó o caso aí pulou não ficou legal deixa executar esse cara num bash calma aí vou copiar esse carinha aqui vai ficar melhor um bash aqui aqui

**[05:25]** beleza, ficou a mesma coisa, mas aqui ó Celsius e a máquina. Se eu escalar aqui WCTL, Scale, Deployment, API, se o nome é API mesmo, já tem alguns rodando, deixa eurar, vamos lá, vou aqui executar novamente aqui é que o carro na frente a vnch, já mudou também. Então eu consigo acessar aqui externamente, coisa que eu não conseguia fazer quando utilizava o Cluster IP. Agora vou fazer um outro teste aqui, vou aproveitar esse Bash aqui aberto já e vou executar novamente um pod em modo interativo para fazer aqui um teste utilizando o meu service. barra ubuntu curl ping test restart never rm barra bin barra bash

**[07:10]** aqui não quis executar, deixa eu botar aqui no terminal deixa eu ter aqui o comando foi, porque o bash aqui do windows problema quando é que em tty vamos lá eu vou executar aqui a mesma no vs code cadê? tá aqui vou criar aqui beleza ó lá, mesma coisa consegui também pingar pra minha máquina, só que dessa forma aqui eu tô pingando externamente eu tô indo para fora e voltando eu quero fazer isso utilizando o meu serviço que vai ser o serviço lá que que vai ser no caso o nome do meu service. Deixa eu botar aqui.

**[08:28]** No caso aqui é o API Service. Ele não consegue acessar. Por quê? Porque como eu estou utilizando o serviço internamente eu tenho que utilizar ele no molde do cluster IP porque eu não tô utilizando aí como no de porte eu não tô acessando aí pelo nó se eu acessar pelo nó funciona como a gente viu só que eu tô indo na internet e voltando e eu não preciso disso eu posso acessar internamente porque eu estou na mesma rede. Eu tenho que utilizar ele como cluster IP. E para isso, eu tenho que tirar essa porta, porque essa porta aqui é só no tipo NodePort.

**[09:15]** Quando é o cluster IP, é a porta do CERC, no caso aqui, a 80. Se eu executar, está na hora. Funciona. Então, tenham sempre em mente, quando você for utilizar como NodePort, você for acessar externamente, é o IP do nó da sua máquina, de qualquer nó do seu cluster, a porta que ele te fornecer para NodePort, só que quando você for utilizar internamente, você usa como cluster IP. Então, é assim que funciona o service do tipo NodePort.

---

← [ClusterIP](../m08-entendendo-services/dp15-m08-a02-clusterip.md) · [LoadBalancer](../m08-entendendo-services/dp15-m08-a04-loadbalancer.md) →
