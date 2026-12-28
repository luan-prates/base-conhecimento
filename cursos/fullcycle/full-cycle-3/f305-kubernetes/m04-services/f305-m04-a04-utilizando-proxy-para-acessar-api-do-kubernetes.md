---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Kubernetes"
modulo: "Services"
aula: 4
titulo: "Utilizando proxy para acessar API do Kubernetes"
duracao: "06:07"
status: transcrita
conteudo_id: 6857
video_id: "be4a824c-c33e-4334-8877-7333fe090611"
temas: []
---

# Utilizando proxy para acessar API do Kubernetes

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Kubernetes](../f305-kubernetes.md) › [Services](f305-m04-services.md)

← [Diferenças entre Port e targetPort](../m04-services/f305-m04-a03-diferencas-entre-port-e-targetport.md) · [Utilizando NodePort](../m04-services/f305-m04-a05-utilizando-nodeport.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora que você entendeu como que funciona o service, você também entendeu a diferença entre port e target port, eu quero mostrar um pouquinho mais a fundo pra você também como que o kubernetes ele funciona em relação a API e da onde que vem essas informações, inclusive quando a gente está trabalhando ali com o kubectl. Como você pode perceber, o kubectl nada mais é do que um binário executável, que ele é um client, um command line interface que se comunica com a API do kubernetes através de certificados autenticados. Agora essa API do kubernetes ela pode ser acessada diretamente, e é isso que eu quero mostrar, inclusive para mostrar esse nosso service aí pra você. Wesley, como que eu consigo acessar a API do kubernetes? Primeiramente, o que você tem que entender é que o kubernetes, nesse nosso caso, ele está numa rede fechada dele, ok? E a gente está de fora. Como que eu consigo entrar nessa rede do kubernetes para daí, por exemplo, acessar a API desse cara? Então é por conta disso que nós temos aqui um comando que a gente chama de kubectl proxy. Ele gera um proxy da sua máquina com o cluster kubernetes para você conseguir fazer esse acesso. Como é que funciona? Você coloca assim, kubectl proxy --port 8080, por exemplo, ok?

**[01:33]** Vou dar um enter agora aqui, e ele está servindo aqui pra mim esse meu proxy. Então toda vez que eu acessar a porta 8080, eu vou bater na API do meu kubernetes. Como assim Wesley? Dessa forma, localhost 2.8080, você vai ver aqui que eu caí aqui na listagem de todos os objetos, APIs aqui do kubernetes. Legal? Olha só, tudo isso aqui é o kubernetes que está expondo pra mim aqui, legal? Uma das APIs que a gente utiliza é a API v1, que é exatamente que a gente está utilizando para entrar nos nossos services. Então você vai ver aqui que tem bindings, config maps, endpoints. Então se eu colocar aqui, por exemplo, service, deixa eu ver se ele acha aqui, que é service accounts, aqui service, eu tenho um objeto do tipo service, e nesse caso ele está mostrando pra mim a listagem de permissões, short names, svc, como eu normalmente coloco, service proxy, mas o grande ponto aqui é o seguinte, por exemplo, se eu colocar, até tem completo aqui, se eu colocar, deixa eu dar um enter, namespaces barra default, que é o namespace default que a gente estava trabalhando, depois a gente vai falar mais sobre namespaces, mas service e o nome do nosso serviço, você vai ver aqui que eu estou acessando o endpoint desse service que a gente criou. E nesse endpoint ele vai trazer as principais alterações, data de alteração, porta que está liberada, target port, port, target port, protocolo, o selector que é app go server,

**[03:17]** o tipo desse cara que é um cluster IP. Então você vai conseguindo aqui nesse caso, ter mais informações ou aquelas specs que a gente acabou setando, em relação àquilo que a gente está fazendo. Então isso aí é uma coisa assim, bem interessante para você entender um pouco mais o que está por trás do Kubernetes. Qualquer coisa que acontece no Kubernetes é feito através da API, e aí está a API disponível para você conseguir acessar, fazer suas consultas. Uma vez que você consegue entender isso, as coisas vão ficando um pouco mais claras, porque você consegue entender o que está por trás, você que entende que não existe uma mágica negra que acontece ali no Kubernetes. Não, é um monte de API, quando eu digito kubectl apply etc, basicamente ele está fazendo uma requisição em um desses endpoints para criar um novo pod, para criar um deployment ou para fazer qualquer coisa desse tipo.

**[04:19]** Então aqui foi mais a nível de curiosidade para você, mesma coisa aqui em relação ao deployment. Deixa eu ver se eu consigo aqui, deixa eu ver se é deployment, não, acho que é deployment. Bom, anyway, depois eu pego o link, o endereço inteiro aí para você, mas a gente consegue, acho que é deployments mesmo né, deployments barra go server, deveria ser alguma coisa assim. Mas depois eu dou uma olhada, não sei se é no v1 ou na API normal, mas era no v1 na realidade. Bom, anyway, o grande ponto aqui para você se ligar, é que você sim pode começar a brincar com isso, depois se você quiser ir mais a fundo no Kubernetes, você pode ir no google, no site do Kubernetes, botar o reference guide da API do Kubernetes e daí você consegue navegar sobre os objetos e entender um pouquinho tudo melhor.

**[05:20]** O grande ponto aqui mesmo é, eu quero garantir que você saiba que não existe mágica por trás do Kubernetes, eu quero que você saiba que o que a gente está fazendo, está sendo sempre baseado numa lógica e até agora foi a lógica aonde a gente está trabalhando com esses serviços, a gente está trabalhando aqui com rede, então a minha máquina ela foi capaz de acessar aqui o Kubernetes para brincar com isso aí. Maravilha? Então essa que é a nossa ideia aqui principal, no nosso próximo vídeo a gente vai partir para um outro tipo de serviço, NodePort, vamos lá!

---

← [Diferenças entre Port e targetPort](../m04-services/f305-m04-a03-diferencas-entre-port-e-targetport.md) · [Utilizando NodePort](../m04-services/f305-m04-a05-utilizando-nodeport.md) →
