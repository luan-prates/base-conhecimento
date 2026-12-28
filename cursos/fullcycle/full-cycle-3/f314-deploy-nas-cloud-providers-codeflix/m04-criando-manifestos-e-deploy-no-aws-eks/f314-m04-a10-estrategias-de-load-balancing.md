---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Deploy nas Cloud Providers - Codeflix"
modulo: "Criando manifestos e Deploy no AWS EKS"
aula: 10
titulo: "Estratégias de Load Balancing"
duracao: "05:11"
status: transcrita
conteudo_id: 14966
video_id: "189b2442-29ed-4394-acfe-ba74f7138f85"
temas: []
---

# Estratégias de Load Balancing

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Deploy nas Cloud Providers - Codeflix](../f314-deploy-nas-cloud-providers-codeflix.md) › [Criando manifestos e Deploy no AWS EKS](f314-m04-criando-manifestos-e-deploy-no-aws-eks.md)

← [Primeiro Deployment](../m04-criando-manifestos-e-deploy-no-aws-eks/f314-m04-a09-primeiro-deployment.md) · [AWS Load Balancer Controller](../m04-criando-manifestos-e-deploy-no-aws-eks/f314-m04-a11-aws-load-balancer-controller.md) →

## Transcrição

**[00:00]** Pessoal, quando nós criamos um service do tipo Load Balancer no EKS, o que vai acontecer automaticamente é que o EKS vai provisionar para nós um Load Balancer clássico, um Classic Load Balancer, que é um produto já meio que legado na AWS, eles mantêm esse produto lá, mas eles recomendam que a gente utilize, sempre que nós precisarmos de um Load Balancer, ou um Network Load Balancer, ou um Application Load Balancer. A questão é que quando nós criamos um cluster, automaticamente vem ali um controlador legado que sempre que nós criamos um Service Load Balancer, ele vai criar esse Load Balancer clássico. Bom, e por que não funciona? Por que nós não podemos, então, utilizar esse Service aqui para a nossa aplicação e utilizar mesmo esse Load Balancer clássico? A questão é que um Load Balancer clássico não se comunica com o Fargate.

**[00:47]** Ele vai funcionar simplesmente quando nós temos ali no nosso data plane node groups que estão no EC2. Com o EC2 ele vai funcionar, mas de qualquer forma, mesmo utilizando o EC2, a AWS não recomenda que você utilize o load balancer clássico. Então, como nós criamos um service que vai utilizar ou um Application Load Balancer ou um Network Load Balancer? Bom, nós temos um controlador customizado. A AWS disponibilizou um controlador que vai criar um desses dois recursos. Nós precisamos, para isso, habilitar aqui no nosso cluster. Bom, quando nós criamos, então, um service do tipo Load Balancer, tendo esse controlador no nosso cluster esse controlador customizado automaticamente a WS vai criar um Network load balancer tá então lembre-se disso Network load balancer que opera na camada 4 do modelo ozzy caso você conheça aí conceitos de rede mas basicamente a camada 4 é a camada de transporte e aí as regras de roteamento elas são baseadas somente em IP e porta, mas vai cumprir aqui o nosso objetivo, o objetivo de nós rotearmos ou de nós fazermos o load balancing para os nossos pods específicos, tá?

**[01:58]** Só que nós temos um problema, então para cada um dos nossos pods, né, para cada um dos nossos componentes ali da nossa aplicação, que nós precisarmos de um service, nós precisarmos expor esse service, porque nós temos APIs ali nos nossos pods que precisam ser expostas, nós vamos então precisar de criar um novo Network Load Balancer para cada um desses services? Bom, basicamente é isso. A questão é que um Network Load Balancer é um recurso extremamente caro da AWS e é um recurso também muito parrudo. Então, com um único load balancer, você conseguiria rotear ali muito provavelmente o tráfego da sua aplicação inteira para o seu cluster inteiro. Mas nesse tipo de arquitetura a gente não consegue, ou nesse tipo de design, da forma como nós estamos modelando aqui a gente não consegue reaproveitar um load balancer um network load balancer a não ser que a gente utilize um ingress o ingress do NGINX por exemplo e aí ao invés de nós termos vários serviços do tipo load balancer aqui nós vamos ter um único serviço load balancer que vai direcionar para esse Ingress, tá? E aí o NGINX Ali, o NGINX Ingress que vai fazer O roteamento específico, que vai direcionar Para cada um dos selectors Específicos Essa é uma das opções, tá? Funciona, nós vamos Ter ali o Network Load Balancer Que tem também a vantagem de trabalhar com o protocolo UDP, caso você Pre, algo bem parrudo, porém você perde um pouco do desempenho tendo essa camada intermediária, tendo esse ingress intermediário e também vai ser um recurso a mais que você precisa gerenciar, que você precisa cuidar do auto-scaling e assim por diante.

**[03:36]** Mas nós temos uma outra opção, nós não precisamos nos prender a essa opção. Nós podemos criar um único ingress, porém um ingress específico aqui que vai criar um Application Loan de Balancer. Então ao invés de nós criarmos um NGINX ingress, por exemplo nós vamos criar um AWS Application Loan de Balancer ingress, nós veremos como nós fazemos isso e nesse ingress nós definimos as nossas rotas nesse ingress e ali nós vamos ter todo o nosso redirecionamento. Por quê? Porque o Application Load Balancer consegue trabalhar na camada 7. Trabalhando na camada 7, nós conseguimos criar regras de roteamento baseadas, por exemplo, na rota da sua requisição. Então, nós conseguimos colocar todas as regras nesse serviço, ou nesse ingresso, melhor dizendo, e todas essas rotas serão configuradas no nosso Application Load Balancer.

**[04:28]** Então, agora nós não temos mais essa camada intermediária, nós não temos mais esse ingress de NEX, por exemplo, todo o roteamento já acontece automaticamente no Application Load Balancer. Então, você escolhe aí sua abordagem favorita. O que eu vejo mais sendo utilizado é esse ingresso do tipo apliquei colou de balançar tá bom mas vamos fazer aqui primeiro um exemplo utilizando o nosso serviço utilizando o network load balancer apontando somente para o nosso para os nossos potes que nós já criamos ali com o engineginx, mas depois nós vamos ajustar para trabalhar com o Application Load Balancer, tá bom? Porém, nós faremos isso na nossa próxima aula. Vejo você lá!

---

← [Primeiro Deployment](../m04-criando-manifestos-e-deploy-no-aws-eks/f314-m04-a09-primeiro-deployment.md) · [AWS Load Balancer Controller](../m04-criando-manifestos-e-deploy-no-aws-eks/f314-m04-a11-aws-load-balancer-controller.md) →
