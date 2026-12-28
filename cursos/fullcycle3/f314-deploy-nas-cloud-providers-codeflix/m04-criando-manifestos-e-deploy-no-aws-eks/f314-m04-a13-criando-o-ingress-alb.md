---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Deploy nas Cloud Providers - Codeflix"
modulo: "Criando manifestos e Deploy no AWS EKS"
aula: 13
titulo: "Criando o ingress ALB"
duracao: "07:19"
status: transcrita
conteudo_id: 14969
video_id: "a77b1489-f3e4-49fd-8820-6aac3b550d47"
temas: []
---

# Criando o ingress ALB

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Deploy nas Cloud Providers - Codeflix](../f314-deploy-nas-cloud-providers-codeflix.md) › [Criando manifestos e Deploy no AWS EKS](f314-m04-criando-manifestos-e-deploy-no-aws-eks.md)

← [Criando o service Load Balancer](../m04-criando-manifestos-e-deploy-no-aws-eks/f314-m04-a12-criando-o-service-load-balancer.md) · [Diagrama da Solução](../m04-criando-manifestos-e-deploy-no-aws-eks/f314-m04-a14-diagrama-da-solucao.md) →

## Transcrição

**[00:00]** Bom pessoal, o nosso primeiro passo aqui então será a exclusão do nosso service para nós fazermos o desprovisionamento do Network Load Balancer. Então nós podemos aqui executar um kubectl delete-f apontando para o arquivo service.eml. Eu vou ter uma mensagem de erro aqui porque eu já fiz a exclusão desse serviço. E agora nós precisamos entender que o nosso ingress vai fazer o roteamento para o nosso service um service do tipo cluster IP que então de fato fará o redirecionamento, o load balancing para os pods que deram match aqui nos nossos selectors, beleza? Então vamos lá, nós vamos não excluir esse arquivo service, nós vamos simplesmente alterá-lo, nós vamos remover essas annotations, nós não precisamos mais delas e o nosso type de load balancer aqui agora melhor dizendo nosso type do service não será mais load balancer e sim cluster IP então nós teremos aqui um cluster IP beleza e agora nós podemos de novo rodar aqui que o ctl apply-f service tá tá? Nós estamos aqui na nossa namespace codeflix, então, beleza.

**[01:07]** Provavelmente não teremos nenhum problema. E agora, de fato, nós trabalharemos aqui no nosso ingress. E a ideia, novamente, não é trazer detalhes sobre o que é ingress e como ele funciona. Isso o Wesley explica muito bem lá no módulo sobre Kubernetes. Caso você tenha alguma dúvida, você não se recorde muito bem, eu recomendo que você dê uma pesquisada, tá? Eu vou colar aqui a definição do nosso ingress, as especificações, porém só com as informações mais básicas, tá? Então deixa eu colocar aqui o nosso ingress. O API version dele é networking.k8s.io.v1. O tipo é ingress. Nós estamos colocando aqui alguns metadata. O name vai ser nginx ingress. Na nossa namespace code flix com essas labels aqui.

**[01:53]** App nginx. A especificação muito básica. Nós temos uma única rule para o redirecionamento do tráfego HTTP. E nós temos aqui as nossas paths. Primeiro começando com a raiz, na verdade nós temos uma única path, nós temos aqui a path raiz, o path type é prefixo, ou seja, todos os paths a partir de raiz serão redirecionados para esse back-end específico então a partir da raiz vão ser de fato todos os paths e é claro que mais adiante nós vamos alterar aqui, adicionar novas regras e elas não serão a partir da raiz. E o nosso back-end no caso é um service e esse service é o Nginx Service e nós vamos redirecionar o tráfego para a porta 80, tá? São as definições aqui do nosso service, o nome do nosso service e a porta na qual nós estamos trabalhando.

**[02:43]** Beleza? Essas daqui são as informações básicas, porém nós precisamos de adicionar aqui algumas annotations para que tudo funcione da forma esperada. Então deixa eu pegar aqui as anotações, só para garantir que tudo está correto e nós teremos somente duas anotações, somente duas annotations aqui no nosso metadata. Então, vamos colocar aqui annotations, beleza. Nós precisamos do esquema, que é o Internet Facing, e do nosso Target Type, que é o Target Type IP. Então, quando nós estamos trabalhando com o cluster IP, nós utilizamos esse carinha aqui, esse Target Type IP, e o esquema precisa ser Internet Facing para acesso público. Além disso, nós precis Também especificar Um outro carinha aqui que é o ingress Class Name dentro das Nossas especificações e colocamos aqui ALB de Application Load Balancer E é basicamente isso, com esse Ingress aqui nós já teremos o nosso Application Load Balancer Fazendo o redirecionamento conforme nós queremos o balanço conforme nós definimos aqui nos nossos pés então vamos aplicar esse arquivo e o cpl apply menos f e aqui ingresso.com e é meu e nós verificaremos aqui o que vai acontecer se vai funcionar ou não é uma beleza nós já temos aqui o nosso ingresso criado deixa eu só verificar aqui como nós conseguimos pegar os logs tá ou melhor dizendo pegar o status de criação desse ingresso a partir do que você tem alighetti nós passamos aqui ingresso barra nginx ingress ponto n barra n, melhor dizendo de namespace codeflix

**[04:26]** e aqui nós teremos o status de criação do nosso ingress nós temos aqui inclusive o nosso address, o dns name do load balancer que está sendo provisionado agora mesmo lá na nossa conta então vamos dar uma olhada aqui na nossa conta novamente vamos navegar até EC2, vamos até load balancers e aqui nós temos um monte balas crescendo provisionado a diferença é que agora nós estamos falando de um monte de bala ser do tipo application tá então nós vamos aqui esperar que o provisionamento aconteça que o funcionamento finalize e após a finalização eu volto para nós testarmos verificar se tudo está funcionando beleza e pronto pessoal nosso load balança já foi provisionado nós podemos observar aqui o state de active e nós podemos testar nós vamos aqui até os detalhes e nós temos o nosso dns name que nós podemos copiar podemos acessar aqui novamente através do protocolo HTTP e podemos colocar aqui o nosso DNS name e perfeito, estamos aqui já com o nosso Nginx acessível utilizando para isso o load balancer do tipo application, nós podemos aqui verificar as rules, os listeners and rules nós temos aqui um listener na porta 80 que é a porta que nós especificamos, ao clicar aqui nós teremos acesso as nossas rules e olha só que interessante nós temos as nossas condições como o apliquei falou de bala se ele trabalha na camada de aplicação na camada 7 do modelo ósseo do modelo ósseo melhor dizendo nós podemos criar essas rules baseadas no pep então nós temos aqui caso o pf pattern seja barra qualquer coisa, né?

**[06:05]** Nós temos aqui um asterisco indicando qualquer coisa para frente do barra. Nós vamos direcionar o tráfego para esse target group aqui, que são justamente os pods ali que dão match no nosso service. Então, ele vai direcionar para o nosso service. E caso contrário, ele tem uma regra default que vai retornar aqui um status code 404. E é claro que a gente não consegue testar essa regra, né? Porque todos os nossos paths estão caindo nessa primeira condição. Então, olha só que interessante. Nós criamos as regras lá no nosso ingress e essas regras foram mapeadas para o nosso application load balancer. Então, há uma integração aí muito legal, muito interessante entre o Kubernetes e os recursos nativos da própria AWS, tá bom?

**[06:54]** E esse daqui, ou melhor dizendo, essa estratégia, eu acho bem interessante quando nós falamos em acesso público aos nossos recursos no Kubernetes, beleza? Então, a partir de agora, à medida que nós formos definindo os deployments para os nossos microserviços, nós faremos uso desse ingress e vamos atualizar as regras à medida que nós precisamos. Tá bom? Espero que você tenha gostado. Vejo você na nossa próxima aula.

---

← [Criando o service Load Balancer](../m04-criando-manifestos-e-deploy-no-aws-eks/f314-m04-a12-criando-o-service-load-balancer.md) · [Diagrama da Solução](../m04-criando-manifestos-e-deploy-no-aws-eks/f314-m04-a14-diagrama-da-solucao.md) →
