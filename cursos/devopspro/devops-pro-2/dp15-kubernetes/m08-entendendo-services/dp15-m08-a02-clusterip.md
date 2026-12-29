---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Entendendo Services"
aula: 2
titulo: "ClusterIP"
duracao: "12:38"
status: transcrita
conteudo_id: 104
video_id: "d41206bf-8c41-46e6-a69b-5722403344a0"
temas: []
---

# ClusterIP

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Entendendo Services](dp15-m08-entendendo-services.md)

← [Introdução](../m08-entendendo-services/dp15-m08-a01-introducao.md) · [NodePort](../m08-entendendo-services/dp15-m08-a03-nodeport.md) →

## Transcrição

**[00:00]** O service do tipo Cluster IP serve para gerar conexão entre pods dentro do Cluster Kubernetes. Nada externo, não crio conexão externa, só dentro do Cluster Kubernetes. Assim como esse exemplo aqui que eu estou mostrando para você. Ele, no caso, tem o pod A e várias réplicas do pod B. Para me comunicar com eles, eu tenho que utilizar o service do tipo Cluster IP, porque com ele eu vou conseguir me comunicar diretamente com o service e o service vai gerar essa comunicação com os pods e é claro fazer o balanceamento. Vamos dar uma olhada como é que funciona isso na prática. Primeira coisa que tem que rolar aqui é um pod que eu tenha que me comunicar com ele.

**[00:45]** Então eu vou criar aqui um deployment onde eu vou utilizar aquela API conversão que a gente utilizou aí nos vídeos atrás, que converte de Celsius para Fahrenheit e de Fahrenheit para Celsius, que é escrito em Node. Eu vou criar aqui um deployment utilizando ele. Eu só fiz uma pequena alteração que junto com o valor, ele vem também o nome da máquina. Que no caso aqui vai ser o nome do pod. Pra gente ver essa troca, esse balanceamento, a máquina que está respondendo aquela requisição que eu fiz. Então vamos lá vou criar aqui o arquivo deployment.yaml api-version tudo que eu mostrei no vídeo anterior apps-p1-kind deployment uma dica aqui que eu dou essa aqui ó começar a digitar e apertar o tab ele vai autocompletar aqui um plugin do vs code é só tirar aqui ó limpar de boa aí agora eu só troco aqui ó api no caso aqui ó api também api o nome aqui também vou botar api esses caras aqui eu vou tirar por enquanto e aqui eu vou colocar a imagem que é o kubedev.io api-conversão v1 machine-name

**[02:39]** aí aqui eu tenho a imagem que retorna também o nome da máquina deixa eu conferir aqui deployment beleza que template também tá certo é isso aí agora vou executar kubectl apply f beleza tá criado o ctr, get pod, tá lá pode ser criado beleza esperar aí ficar pronto ainda tá criando e tá rodando mas agora eu quero saber o IP dessa desse pó mas agora mas agora eu quero saber o IP desse cara, o id tá aqui ó eu tenho o IP desse pod no cluster, agora eu vou fazer um outro teste aqui, deixa eu abrir aqui um terminal, agora eu vou fazer a mesma coisa que eu fiz lá na odd docker, eu criei um container e entrei em modo interativo fazer aqui a mesma coisa vou criar um pode vou entrar em modo interativo dentro do container que eu tô criando aqui no meu pode eu vou fazer aqui com tudo ctr e branco e e pty e image aqui eu vou utilizar aquela imagem ubuntu curl eu vou executar um curl para acessar

**[04:29]** lá o pod que a gente acabou de criar então vamos lá substr iu substr não rubdev iu ubuntu curl o Ubuntu que eu... tem aqui o nome de ping test restart neverrm barra bim barra bash já entrei aqui em modo interativo e eu vou fazer agora o curl http 2.0 vou botar aqui ip barra temperatura barra temperatura barra Fahrenheit para Celsius para Celsius, vou converter 100 de Fahrenheit para Celsius, executo, eu estou usando também a porta 8080 beleza aqui ó peguei aqui o valor e aqui a máquina se eu for olhar lá na minha lista aqui ó

**[06:18]** diminuir a cadeia tá aqui ó o nome é equivalente só que agora eu vou criar um serviço do tipo cluster IP para eu poder acessar esse pod diretamente sem utilizar o ip porque se eu fizer isso aqui ó por exemplo já não vai ser mais aquele IP, tá vendo? Já mudou. Aqui é o outro pod que tá em modo interativo lá no terminal e aqui é o novo com IP diferente. Então ficar sempre mudando o IP conforme for morrendo os pods e vindo outros, eu não vou conseguir acessar porque eu vou ter que cara não vou conseguir guardar os IPs pra poder acessar. Então vou utilizar agora vez não, name api service lembra que eu falei que tudo gira em torno de labels e selectors no kubernetes para selecionar os objetos aqui é a mesma coisa, vem aqui ó selector app API ele vai pegar todos

**[08:11]** os pods que tem app igual API como label, então vem aqui ports, eu vou fazer agora o bind da porta. Opa, protocolo, vou botar aqui pegar a porta 8080 do meu pod e vou apontar a porta 80 do meu service. Agora, eu vou executar. kubectl apply f service.

**[09:00]** Criou o meu serviço. Eu não coloquei aqui o tipo do serviço, do service, porque por default, quando eu não coloco, o type é cluster IP, mas eu poderia colocar aqui type cluster IP, tranquilo, sem problema nenhum, vou executar aqui novamente, ele trocou, atualizou, mas não faria diferença. Vou ver aqui, Kubectl, Get Services. Aqui, o meu serviço. Ele diz, Cluster IP. Ele me dá o IP. Aqui, o external IP, a gente vai ver lá na frente. E a porta que eu estou utilizando se eu tirar isso aqui e aplicar novamente vai ver que não faz diferença nenhuma mesma coisa não fez nada diferente agora eu vou executar o ctrl lá no terminal utilizando o nome do meu service, eu vou utilizar aqui ó, o API service. Dou um curl aqui, curl, só que agora eu utilizo o nome do service. service barra temperatura paring height para Celsius caso aqui, vou botar um outro valor 200 api service temperatura opa botei aqui errado agora foi tinha colocado aqui errado

**[10:53]** mas aqui ó já pegou o service certinho tá aqui celsius e a máquina é exatamente a que está lá rodando, kubectl get pods, é o mesmo nome agora vou fazer um teste aqui, eu vou replicar 30 escalou vou levantar aqui mais um pouquinho cat pods, está lá criando os meus pods, deixa eu terminar aqui, já criou, agora eu vou fazer aqui a mesma coisa, fazer o cão novamente, já foi uma máquina diferente, vou maximizar aqui, ele vai trocando, porque o service vai fazendo o balanceamento entre os pods.

**[12:26]** Então além dele expor todos os pods para mim, ele vai balanceando as cargas em cada pod. Então é assim que funciona o service do tipo Cluster IP.

---

← [Introdução](../m08-entendendo-services/dp15-m08-a01-introducao.md) · [NodePort](../m08-entendendo-services/dp15-m08-a03-nodeport.md) →
