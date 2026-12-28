---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Kubernetes"
modulo: "Passos práticos"
aula: 8
titulo: "Criando um service"
duracao: "06:10"
status: transcrita
conteudo_id: 17810
video_id: "0ab544d7-35c7-489c-b18a-0e1acf08f79c"
temas: []
---

# Criando um service

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Kubernetes](../f423-kubernetes.md) › [Passos práticos](f423-m02-passos-praticos.md)

← [Acessando o pod com port-forward](../m02-passos-praticos/f423-m02-a07-acessando-o-pod-com-port-forward.md) · [Deletando os recursos (service e pods)](../m02-passos-praticos/f423-m02-a09-deletando-os-recursos-service-e-pods.md) →

## Transcrição

**[00:00]** Então vamos ver aqui na prática como criar um service para apontar aqui para o nosso deployment. Então vamos lá. Então vem aqui. Agora eu vou criar um service .tml. Beleza? E aqui então a gente vai fazer a nossa declaração dele. É bem fácil. Então aqui a especificação do próprio Kubernetes, como que ele funciona. Então API version, tudo começa com isso. Apps v1. O service é do tipo agora. Esse aqui é o mais importante de tudo. O tipo service. O kind é do tipo service. Metadata. Eu chamo de NginxService. Eu gosto de colocar esse sufixo service aqui, mas quanto faz. Que é só para eu saber o que ele faz. Aqui o spec. O spec que ele está aliando sempre errado.

**[00:46]** O seletor. Qual o seletor que eu estou mandando? Lembra que a gente colocou aqui Nginx? Então eu mando para cá. Então Nginx. E aqui eu passo qual porta que eu vou mandar para lá. Então, ou seja, qual porta eu vou expor aqui? Eu não preciso passar o protocolo. Até que eu posso. Então aqui o protocolo TCP é opcional, o protocolo aqui ele é default, então não tem necessidade, certo? Se eu não passo aqui, eu tenho que fazer um transporte. Tem que alinhar aqui, se ficar um alinhamento errado ele não funciona, certo? Então eu estou expondo a porta 80, mas se eu falasse não, eu quero expor a porta 8080, não a porta 80, esse seu vai expor a porta 8080.

**[01:32]** E ele vai mandar para a porta 80 porque o nosso deployment aqui está expondo a porta 80. Se aqui tivesse expondo a porta 90, então o nosso target aqui, lá para o nosso seletor, nosso seletor aqui, seria 88, seria 90, por exemplo. Então, se aqui é 90, aqui seria 90. E aqui o tipo, load balancer. Lembrando que o load balancer, ele coloca um IP e o cluster IP é um IP interno, onde eu consigo acessar essa aplicação de forma interna. Você consegue comunicar internamente dentro do cluster. Beleza? Então, se tiver tudo certo, posso copiar aqui o caminho relativo e vamos crescar. Vem aqui. opcetl apply -f, olha só, tá errado ali, deixa eu ver aqui que tá errado, pronto, tá aqui, ó, aqui não é apps v1, aqui é simplesmente v1, mais parte, até bom ir familiarizando com esses erros, ó, nosso serviço criado com sucesso, se eu quiser ver um serviço, opcetl get -services, tá aqui, ó, o nosso service aqui, ó, que a gente criou, nosso ending -service do tipo load balancer, e tá com externo ip Pending, por que está com o tipo Pending? Porque ele não vai criar.

**[02:54]** Se você tivesse uma nuvem, uma GCP, uma AWS, uma OCI, enfim, ele já teria um IP público aqui. Demora um tempinho para criar, mas já teria. Está aqui o IP privado dele, que é o Cluster IP, então vai perceber que ele também é um Cluster IP. E se eu tivesse criado ele do tipo Cluster IP, então o tipo dele teria que ser Cluster IP, e teria apenas esse IP, não teria esse externo IP, seria tipo noni aqui também. Veja que ele está expondo a porta 8080. Então, bastaria simplesmente pegar o IP que ele criou aqui, Barra 2.8080 para ter acesso a esse nosso load balancer, que por sua vez vai aprontar lá para os nossos pods bonitinhos. Beleza? Então, agora como que eu consigo acessar esse cara? Então, eu vou fazer aqui um kubectl port-forward. Deixa eu pegar daqui.

**[03:43]** Aqui muda um pouco. Aqui eu passo um service ou simplesmente svc. Aqui se eu tivesse feito também um kubectl get svc, que é um service, uma abreviação, é muito comum utilizar essas abreviações, inclusive muito bom. E aqui eu passo o nome do nosso service, que é o engine service, beleza? E agora aqui eu passo qual porta eu vou expor, exatamente como a gente fez. Então você vai olhar aqui, exatamente a forma que a gente fez aqui. Então eu passo aqui a porta que eu vou expor. Então eu vou expor a porta 8080, escutando qual porta que eu vou expor nela aqui. Aqui eu expus a porta 8080. Se eu tivesse que colocar 9090, eu colocaria 9090. Beleza. Então agora se eu acesso o meu 8080. Vou até por uma porta diferente, 8081.

**[04:36]** Então minha porta 8081 local. Está escutando a porta 8080 do meu service. Se eu venho aqui e coloco 8081. Veja só que deu certo. Veja que eu estou acessando aqui. Bonitão. Está atualizando e está tudo ok. O ponto é, mesmo que eu venha aqui e eventualmente. Esse aqui é um kubectl get pods. Vou deletar este pod aqui. Então eu elegei ele, está um kubectl delete pod, deletei. Ele vai criar um outro, mas se eu venho aqui agora na nossa aplicação e roda aqui, ela continua disponível. No meu caso, meu port forward parou. Deixa eu ver aqui, meu port forward parou. Mas enfim, o ponto é que ele sobe um novo pod, o meu serviço continua funcionando normalmente.

**[05:25]** E a minha aplicação não tem downtime. Eu só dei azar do meu service ter parado por qualquer motivo. Mas isso é só porque está local. Porque em produção você nem precisa fazer esse port forward. Enfim, o ponto é que mesmo que eu delete algum pod aqui, ele vai requerer esse pod e o meu próprio load balancer vai conseguir rotear apenas para os meus pods que estão disponíveis. Então tem conceitos também que a gente pode aplicar aqui para garantir que um service, no caso aqui o Deployment, ele garanta que um pod esteja sempre em um estado saudável. São coisas que a gente vai ver também. Mas o ponto é este. Então a gente tem um service que aponta para esses carinhas aqui. Para os nossos pods aqui do bonitinho. Beleza? É isso aí. E bora continuar.

---

← [Acessando o pod com port-forward](../m02-passos-praticos/f423-m02-a07-acessando-o-pod-com-port-forward.md) · [Deletando os recursos (service e pods)](../m02-passos-praticos/f423-m02-a09-deletando-os-recursos-service-e-pods.md) →
