---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps no Azure"
modulo: "Azure Container Apps"
aula: 2
titulo: "Introdução ao Azure Container Apps"
duracao: "11:12"
status: transcrita
conteudo_id: 1175
video_id: "7c854b9a-e744-4938-a51f-2d052b48a0d1"
temas: []
---

# Introdução ao Azure Container Apps

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps no Azure](../dp17-devops-no-azure.md) › [Azure Container Apps](dp17-m05-azure-container-apps.md)

← [Introdução](../m05-azure-container-apps/dp17-m05-a01-introducao.md) · [Criação do Azure Container Apps](../m05-azure-container-apps/dp17-m05-a03-criacao-do-azure-container-apps.md) →

## Conteúdo

##### Valores

[https://azure.microsoft.com/en-us/pricing/details/container-apps/](https://azure.microsoft.com/en-us/pricing/details/container-apps/)

## Transcrição

**[00:00]** Bom, então vamos começar aqui falando sobre o Azure Container Apps. Mas o que é esse serviço? Por que ele é uma excelente opção se eu quero executar containers no ambiente Azure, principalmente se eu não quero utilizar o Kubernetes? É muito comum, primeiro, antes de qualquer coisa, a gente achar que sempre que vamos trabalhar com containers em produção, nós temos que utilizar o Kubernetes. E isso não é verdade. Muitas vezes você ainda não tem o conhecimento necessário de Kubernetes, e aí, para isso, assiste lá as aulas do Kubernetes Aplicações e o Kubernetes Administração para você se desenvolver e aprender mais. Mas não só o conhecimento, pode ser que a sua equipe não tenha esse conhecimento e pode ser que no projeto que você está trabalhando, o Kubernetes realmente não é uma necessidade.

**[00:55]** E aí, eu não vou trabalhar com containers? Eu não vou ter todos os benefícios do uso de containers na minha aplicação? Você pode. É só você utilizar um serviço gerenciado como o Azure Container Apps, que permite você executar containers no ambiente de cloud sem ter a complexidade do Kubernetes. Então, se a sua equipe ainda não tem habilidade, conhecimento necessário para trabalhar com Kubernetes, se você ainda não tem, se a sua aplicação é simples, você não precisa ter um controle total do ambiente, você pode utilizar o Azure Container Apps. E aqui é um ponto muito importante. Ambiente simples, aplicação simples, não quer dizer que ela não vai ser escalável e que você não vai ter alta disponibilidade. Muito pelo contrário.

**[01:45]** O Azure Container Apps é altamente escalável, ele tem performance e você pode utilizar ele também em aplicações críticas. Então, para falar mais sobre o Azure Container Apps e os recursos dele, eu vou compartilhar aqui com você, eu vou mostrar a página do projeto. O link vai estar aí embaixo na plataforma certo e como eu disse o Azure Container Apps ele é uma opção para você rodar os seus microserviços as suas aplicações em um ambiente serverless pô Fabrício pera aí então eu vou rodar containers no ambiente que eu não vou precisar criar e me preocupar com servidores? É exatamente isso, você vai trabalhar num ambiente, serve leções de todo o ambiente, ele é criado para você dinamicamente e sem você se preocupar com ele, então ele é um serviço PaaS, ele é uma plataforma como serviço, e com ele você consegue rodar não só microserviços, mas qualquer tipo de aplicação que trabalhe com containers.

**[02:49]** Você pode rodar aplicação web, você pode rodar aplicações que processam em background, você pode trabalhar com processamento de mensageria, você pode trabalhar com seus microserviços, com seu front-end, se você quiser, sem problema nenhum. E aí, além disso, além de você ter essas possibilidades, você tem a vantagem de alta escalabilidade, você tem a facilidade do gerenciamento, porque você não vai precisar se preocupar com gestão de cluster nenhum. precisar se preocupar com gestão de cluster nenhum, e além disso, ele tem aqui a possibilidade de você trabalhar com diversos addons, com diversos outros recursos aqui. Por exemplo, o dapper você pode colocar na sua solução, o queda para você executar auto-scaling baseado em evento, e aí você deve estar pensando aí, pô Fabrício, mas esse Dapper e o Keda são recursos que eu rodo no Kubernetes.

**[03:50]** E aí que está a parada. Por debaixo dos panos aqui, o Azure Container Apps, ele roda um cluster Kubernetes. Então, você vê que você ainda tem a vantagem de utilizar um ambiente que se você quiser depois exportar para o Kubernetes, cara, você vai ter muito mais facilidade porque você já está rodando um ambiente muito semelhante ao Kubernetes, só que gerenciado pelo Azure. E além disso, além desses add-ons, você tem recursos de rede onde você consegue expor a sua aplicação no mundo externo, sem problema nenhum, utilizando o Ingress, e também um controle de tráfego, onde você consegue ter várias versões da sua aplicação e fazer, por exemplo, estratégias de deploy complexas, como um Blue-Green Deployment, como um Canary Deployment, como o TXAB, tudo isso você consegue fazer utilizando essa fantástica ferramenta.

**[04:54]** E você agora deve estar pensando, pô, beleza Fabrício, ele não utiliza Kubernetes, mas como é que eu faço para executar o deploy no Azure Container Apps? É simplesmente clicar ali e tudo funciona, tudo acontece? Mais ou menos, ele é bem simples de fazer, mas é importante você entender alguns conceitos antes. Como é que funciona a arquitetura do Azure Container Apps? Então, eu tenho aqui um diagrama que mostra aqui essa estrutura, essa arquitetura. E para começar, quando eu vou trabalhar com o Azure Container Apps, o primeiro elemento que eu vou ter que criar é o meu environment. E o que é esse environment? É o meu ambiente onde eu vou executar um ou mais containers, uma ou mais aplicações.

**[05:46]** Então, nesse environment, você vai especificar conectividade de rede, acessos, subnets, vnets, região onde você vai executar. Quanto de recurso computacional você vai querer deixar disponível para trabalhar com o seu ambiente, não quer dizer que você vai alocar isso imediatamente, é só um preset para você executar as suas aplicações, e aí dentro do environment você vai ter um container app, que vai ser a sua aplicação, vai ser uma das suas aplicações que vão rodar naquele ambiente. Dentro de um environment, eu posso ter mais de um container app. Eu posso ter vários aqui, se eu quiser. Eu posso ter o meu back-end, eu posso ter um worker que vai se comunicar com uma mensageria e tudo mais.

**[06:37]** E aí, para cada container app, eu vou ter ali as revisions. O que é uma revision? A revision é a versão da sua aplicação. Toda vez que você for executar a sua aplicação no container, você vai ter a versão. Versão 1, versão 2, versão 3, versão 4, por aí vai. Cada uma dessas versões vai ter ali a sua revision. E aí, dentro de cada revision, eu vou ter ali as réplicas, que dentro de cada réplica eu vou ter ali um ou mais container. Pô Fabricio, então o Azure Container Apps funciona parecido com o pod. Tem ali um ou mais containers dentro do pod e eu consigo ter vários containers dentro aqui da mesma réplica?

**[07:24]** É exatamente isso. Dentro de mesma réplica? É exatamente isso. Dentro de uma réplica, você vai ter você pode ter mais de um container, e aí você pode trabalhar aqui com sidecar e tudo mais. E para cada nova versão que você vai criar, você vai ter ali a sua revision. Então, você tem o environment, você tem o container apps, você tem a revision, e aí o container apps, você tem a revision e aí dentro você vai ter a réplica e os seus containers, fechou? Então é assim que funciona a arquitetura aqui do Azure Container Apps. Agora, valores. Como é que funciona em relação a valores? Se a gente vir aqui em pricing, a gente consegue ver mais ou menos como funciona. E aí tem um ponto muito importante. Você vai pagar pelo consumo computacional de cada aplicação.

**[08:16]** Como ele trabalha com ambiente serverless, você vai trabalhar provisionando esse ambiente computacional só quando você for executar a sua aplicação. Então você vai pagar exatamente o que você estiver consumindo. Provisionando esse ambiente computacional só quando você for executar a sua aplicação. Então, você vai pagar exatamente o que você estiver ali consumindo, certo? E aí tem toda aquela camada de uso, você pode ter contrato de um ou três anos para pagar menos e tudo mais. Mas aqui, eu vou botar um exemplo utilizando a região East US e aqui colocando em real. Aí eu estou nessa cotação aqui agora, considera que a cotação está ali 5,869 pelo dólar. Eu não sei como está a cotação aqui nesse momento que eu estou gravando o vídeo, mas está ali em torno de 6 reais vai um pouquinho para cima um pouquinho para baixo então aqui é um valor assim perto do real mas assim mais otimista se você quiser é só você depois colocar a cotação aqui fazer a conversão corretamente certo E aí você vai ver aqui ó quanto que você vai pagar por consumo de recurso, o recurso ativo, ou seja, que você está utilizando nesse momento, que está sendo utilizado pelo seu container.

**[09:33]** E aí aqui tem em vCPUs, e aí ele mostra aqui 0.0001409 por segundo, no caso de VCPU. Aí aqui tem os outros planos, né? Aqui é pagando por demanda. Aqui é com o saving plan de um ano e aqui de três anos. Você vê que, assim, a conta diminui bastante, né? Você tem uma economia aqui de 15%, aqui de 17% e por aí vai. E aí aqui eu tenho também o consumo de memória em gigas. Aí tem aqui, ó, 0.00 0000 177 por segundo. E aqui no caso de você estar trabalhando com servers também em GPU, caso você precise aí de processamento de GPU.

**[10:25]** Então, assim, é um custo acessível, se você está pensando aqui em colocar a sua aplicação, e como você trabalha com um modelo de serverless, você vai ser cobrado, você vai ser cobrada exatamente com o que você está utilizando naquele momento em cada container, em cada réplica. Então, vale muito a pena, principalmente se você quiser ter pouco trabalho em relação a gerenciamento de ambiente. Certo? Bom, então agora que você entende o que é o Azure Container Apps, as vantagens, os recursos, quando que você vai utilizar, vamos, na prática agora, criar aqui o Azure Container Apps as vantagens os recursos quando que você vai utilizar vamos na prática agora criar aqui o Azure Container Apps utilizando o terraform

---

← [Introdução](../m05-azure-container-apps/dp17-m05-a01-introducao.md) · [Criação do Azure Container Apps](../m05-azure-container-apps/dp17-m05-a03-criacao-do-azure-container-apps.md) →
