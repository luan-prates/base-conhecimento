---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Deploy nas Cloud Providers - Codeflix"
modulo: "Criando manifestos e Deploy no AWS EKS"
aula: 12
titulo: "Criando o service Load Balancer"
duracao: "04:23"
status: transcrita
conteudo_id: 14968
video_id: "eb3c287d-9520-463e-b639-0e420379cffd"
temas: []
---

# Criando o service Load Balancer

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Deploy nas Cloud Providers - Codeflix](../f314-deploy-nas-cloud-providers-codeflix.md) › [Criando manifestos e Deploy no AWS EKS](f314-m04-criando-manifestos-e-deploy-no-aws-eks.md)

← [AWS Load Balancer Controller](../m04-criando-manifestos-e-deploy-no-aws-eks/f314-m04-a11-aws-load-balancer-controller.md) · [Criando o ingress ALB](../m04-criando-manifestos-e-deploy-no-aws-eks/f314-m04-a13-criando-o-ingress-alb.md) →

## Transcrição

**[00:00]** E aí pessoal, tudo bem? Bom, vocês podem observar aqui pelo meu terminal que o deployment já foi concluído e eu já tenho o meu AWS Load Balancer Controller disponível no meu cluster. Isso significa então que eu posso dar um apply no arquivo service.eml e então eu terei um Network Load Balancer disponível? Bom, quase. Na verdade, se você executar aqui este apply com o arquivo service.eml dessa forma, um Network Load Balancer de fato será criado, será um network load balancer válido, funcionará, porém, somente dentro da sua VPC, tá? Então, ele cria esse network load balancer por default, privado, interno, com esquema interno. Bom, para que a gente altere isso, para que a gente mude esse comportamento, nós precisamos utilizar as annotations.

**[00:46]** Nós temos algumas annotations aqui que vão permitir o acesso público a esse Network Load Balancer. Nós podemos então colocar as seguintes annotations que eu já tenho aqui. Então são essas três annotations aqui. Nós temos o type external, nós temos o nlb target type ip e nós temos que o esquema agora será internet facing ao invés de internal é isso e agora de fato era a última coisa que nós precisávamos aqui alterar para nós termos o nosso load balancer e conseguir conseguirmos acessar a nossa aplicação tá no nosso caso o endnex por enquanto então vamos voltar aqui para a pasta AWS e eu vou rodar o kubectl apply menos f e vou passar aqui o nosso service.eml e nós vamos aguardar aqui que esse service esteja disponível nós podemos então executar aqui o kubectl get services na nossa namespace que no caso é codeFlex.

**[01:48]** Beleza? Vamos aguardar aqui a execução. E nós temos agora aqui o provisionamento deste service do tipo load balancer. E olha aqui, nós já temos um external IP, tá? Nós podemos acompanhar o provisionamento desse recurso através do próprio console da AWS. podemos acompanhar o provisionamento desse recurso através do próprio console da AWS. Então, nós podemos vir aqui no console, acessar o serviço EC2, beleza? E a partir aqui desse serviço EC2, nós conseguimos acessar o nosso Load Balancer. Nós vamos até Load Balancers, e aqui nós temos o nosso Load Balancer sendo provisionado. Você pode observar aqui que o type desse Load Balancer é Network e que ele está no status de Provisioning. Beleza? Ele é Internet Face, então nós vamos conseguir acessar publicamente sem problema algum.

**[02:36]** Nós temos, inclusive, aqui Network Mapping, tá? Beleza? Tudo isso daqui é configurado pela própria AWS, nós não precisamos fazer isso de forma explícita, e nós temos o nosso listener na porta 80, porque nós definimos ali a porta do nosso service como sendo a porta 80, e ele está fazendo forward para os nossos pods de acordo com os selectors que nós definimos. Esse provisionamento aqui costuma demorar um pouquinho Ainda está como provisioning Assim que ele mudar o state para ativo Nós vamos conseguir aqui fazer um teste E verificar se de fato O nosso load balancer vai funcionar E aqui está O nosso network load balancer agora está com O state de active Nós podemos descer aqui e pegar o nosso O nosso DNS O nosso DNS name.

**[03:25]** Beleza, copiei aqui. E agora nós vamos testar. Nós precisamos utilizar aqui o protocolo HTTP. Não pode ser o HTTPS, porque nós habilitamos somente a porta 80 e nós estamos trabalhando ainda com SSL. E perfeito, nós temos aqui o nosso Welcome to Indynex, ou seja, o nosso roteamento está funcionando perfeitamente. Podemos dar vários refresh aqui. E agora sim, nós temos um template para a nossa aplicação. Todos os micro serviços agora que precisarem de acesso externo, nós temos aqui como fazer isso utilizando o nosso service do tipo Load Balancer, que provisiona um network Load Balancer. Porém, como eu expliquei anteriormente nas estratégias de Load Balancing, essa não é a única forma, nós temos uma forma que eu acho melhor, vai depender aí da situação para o nosso cenário, eu recomendo que a utilização de um Application Load Balancer e para isso nós iremos também criar um REST, porém nós faremos isso a partir da próxima aula, vejo você lá!

---

← [AWS Load Balancer Controller](../m04-criando-manifestos-e-deploy-no-aws-eks/f314-m04-a11-aws-load-balancer-controller.md) · [Criando o ingress ALB](../m04-criando-manifestos-e-deploy-no-aws-eks/f314-m04-a13-criando-o-ingress-alb.md) →
