---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Kubernetes"
modulo: "Passos práticos"
aula: 6
titulo: "Criando o primeiro deployment"
duracao: "06:11"
status: transcrita
conteudo_id: 17808
video_id: "8df25457-3744-4871-886b-5945256099df"
temas: []
---

# Criando o primeiro deployment

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Kubernetes](../f423-kubernetes.md) › [Passos práticos](f423-m02-passos-praticos.md)

← [Criando PODs e escalando](../m02-passos-praticos/f423-m02-a05-criando-pods-e-escalando.md) · [Acessando o pod com port-forward](../m02-passos-praticos/f423-m02-a07-acessando-o-pod-com-port-forward.md) →

## Transcrição

**[00:00]** Agora a gente vai repetir o mesmo processo, porém de forma declarativa. Ou seja, nós vamos criar um arquivo YAML para declarar aqui os nossos pods do Kubernetes. Então vamos lá. Para isso, eu vou criar aqui uma pastinha chamada k8s, para ficar todas as nossas configurações do k8s. E aqui dentro eu vou criar o nosso primeiro deployment. Então eu vou chamar de deployment .emul. Beleza. Primeira coisa que eu preciso colocar nele. Passo um API version, lembrando que esse vai gerar o Kubernetes em si, a especificação dele, API version, vou passar apps v1, deixei ele completando para mim, o tipo é deployment, aqui eu vou passar um metadata, esse metadata é o nome deste carinha aqui, eu vou chamar ele de, por exemplo, nginx deployment, para ficar bem claro, labels, eu vou colocar aqui uma label para identificar esse cara, Lembrando que essa label aqui é opcional, vou selecionar um alias para ele, vou deixar o mais simples possível para a gente não confundir.

**[01:11]** Então aqui eu vou criar um spec, a especificação, que é a parte mais importante. Eu vou botar um tab aqui e explico o item a item. Então eu estou falando assim, este é o template, eu vou ter três réplicas, aliás, eu vou deixar quatro, igual estava aqui no Nginx, a gente entra lá. Aqui eu defino qual é o seletor, chamado Nginx, ou seja, guarda essa informação aqui, porque este é o seletor de qual... container que eu estou mandando. Então, aqui eu defino o template, nessa próxima configuração, vou passar aqui o nosso appSelector, que é o Nginx, lembra que eu vejo que está Nginx aqui, Nginx aqui, e o nosso container, a especificação dele, está acertado aqui também. Lembra que esse Nginx aqui eu vou pôr latest. Beleza. Vou simplesmente deixar o Nginx que ele vai pegar a versão latest. Então, eu defino quantos pods eu vou ter, o nosso selector, no caso Nginx, o template, desse carinha aqui, passando todas as configurações de full.

**[02:10]** No caso, eu defino apenas nossa label, que é o nosso match ali, o mesmo que eu coloquei, tem que colocar aqui também. E aqui entra todos os containers desse deployment. Então, vai ser todos os nossos containers criados aqui dentro. Então, ele pode ter mais de um container. E vice-versa ali, a gente vai entendendo esses conceitos na prática aqui. E aqui eu defino nossos containers. Aí eu estou dando o nome para ele, Nginx, qual imagem eu vou utilizar, no caso Nginx Latest, lembrando que se a gente tiver essa atualização, se fosse uma aplicação, eu passaria aqui o nome dessa imagem, aí eu poderia pegar essa imagem de repositórios, que depois a gente vai ver depois também, mas por default ele vai pegar lá do Docker Hub, e a versão, então eu colocarei uma V2, por exemplo, para pegar uma versão atualizada.

**[02:59]** E aqui eu vou falar quais portas eu estou expondo, no caso aqui o Nginx ele roda na porta 80. Então, logo... eu declarei a porta 80. Se eu tivesse colocando essa aplicação rodando aqui dentro desse container, esse container aqui, expusesse mais de uma porta, aí eu poderia especificar ela aqui. Então, assim, posso passar uma regra com quais portas eu estou especificando, quais portas eu estou expondo. Então, perceba que é um arquivo relativamente simples. Então, basicamente, esse aqui é o que você vai utilizar para a maioria dos casos de deployment. Obviamente, tem outras configurações que a gente vai aprofundando aqui, mas, no geral, é isso. Então, como que a gente aplica esse cara? Muito simples, então eu faço um kubectl apply, "-f", vai informar qual que é o arquivo, nosso arquivo vai identificar o YAML, se eu fizer isso aqui ele vai aplicar todos os arquivos dentro do YAML, mas eu vou pegar nosso arquivo deployment.yaml.

**[03:48]** Então eu coloco esse comando com a barra aqui, e, ó, tem algum erro aqui, falando que o nosso version v1 tá errado. Aqui que eu fiz errado. Então o que é importante aqui, ó, você copia. Copia para evitar ter erros porque como eu simplesmente foi digitando aqui alguma coisinha passou batido provavelmente alinhamento etc aqui ó é um alinhamento aqui ó esse spec ele é na mesma indentação aqui então shift tab para voltar e agora sim deixa eu ver se tiver tudo certo ó lá criou você dá um kubectl get pods aqui veja que fez aquele mesmo processo e tá criando os pods aqui já tem um garantido todos os nossos pods running. Então, todo aquele procedimento que a gente fez antes, refiz aqui agora, porém agora de forma declarativa.

**[04:44]** Se eu quiser deletar, kubectl delete, "-f", k8s, yaml, pegar o nosso arquivo deployment.yaml. Se eu for aqui agora, kubectl get pods, vai ver que deletou todos aqueles pods. A vantagem aqui é que eu estou fazendo de forma declarativa. Então, isso que eu posso abrir para um GitHub da vida, um GitLab, e ter toda essa especificação amarrada aqui. Na próxima aula eu vou mostrar algo bem legal. Que a gente vai conseguir acessar essa aplicação. Eu posso acessar ela através do próprio pod. Ou seja, eu posso acessar o pod. Mas não faz muito sentido. Porque um pod pode morrer. Inclusive. Deixa eu mostrar aqui. Que legal. Deixa eu fazer aqui o apply de novo. Para ele criar.

**[05:30]** kubectl get pods. Vou deletar esse pod aqui. Perceba que o final dele aqui é um bash script. Então, kubectl delete pod, e eu passo o nome do pod que eu vou deletar. Deletou. Se eu der um kubectl get pods aqui, vai ver que ele criou um novo pod. Então perceba, o próprio Kubernetes garante que o estado que a gente desejou definido no nosso arquivo YAML, ele vai ser respeitado. Então, se um pod morrer e eu falo que eu preciso de quatro pods, ou seja, a gente está falando que precisa de quatro réplicas aqui. Ele vai garantir que têm as quatro réplicas funcionando, sempre rodando. Beleza

---

← [Criando PODs e escalando](../m02-passos-praticos/f423-m02-a05-criando-pods-e-escalando.md) · [Acessando o pod com port-forward](../m02-passos-praticos/f423-m02-a07-acessando-o-pod-com-port-forward.md) →
