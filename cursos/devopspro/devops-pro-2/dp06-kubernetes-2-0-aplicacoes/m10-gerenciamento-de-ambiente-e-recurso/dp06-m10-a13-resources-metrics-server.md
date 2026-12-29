---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Gerenciamento de Ambiente e Recurso"
aula: 13
titulo: "Resources - Metrics Server"
duracao: "11:11"
status: transcrita
conteudo_id: 738
video_id: "4dcef693-981f-4acd-a349-9bec9852e4f9"
temas: []
---

# Resources - Metrics Server

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Gerenciamento de Ambiente e Recurso](dp06-m10-gerenciamento-de-ambiente-e-recurso.md)

← [Resources - Introdução](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a12-resources-introducao.md) · [Resource Limits - CPU](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a14-resource-limits-cpu.md) →

## Conteúdo

Projeto Metrics Server:
 https://github.com/kubernetes-sigs/metrics-server

## Transcrição

**[00:00]** Antes da gente começar aqui a verificar como reservar recurso computacional para o pod ou como limitar, eu quero mostrar para você como trabalhar verificando os recursos computacionais, o consumo de recursos dentro do meu cluster Kubernetes. E para fazer isso, eu preciso executar certos comandos e eu também tenho que ter aqui uma ferramenta, um addon instalado no meu cluster. E eu quero te mostrar aqui tudo isso para você verificar se o seu cluster Kubernetes já tem isso e caso não tenha, você implementar. Beleza? Então, eu aqui no caso, deixa eu compartilhar a minha tela, eu tenho aqui um cluster Kubernetes, executando aqui, ó, kubectl get nodes, eu tenho um cluster Kubernetes simples,ando aqui o kubectl get nodes eu tenho um cluster kubernetes simples utilizando o kind você pode verificar isso em qualquer cluster kubernetes que você tenha para saber quanto que um nó ou um pod está consumindo ali de recurso naquele momento eu vou executar o kubectl topnodes ou top pod se você quiser ver o consumo dos seus pods executando aqui ó ele mostra que o magic api não está disponível e eu posso fazer isso também para verificar consumo do pod aqui ó kubectl top pod caso aqui, eu não tenho nenhum pod rodando no meu namespace default, mas eu posso botar aqui no caso o namespace cube system, certo?

**[01:34]** E aí também vai mostrar que não tem aqui o metric API disponível. O que é isso? Significa que eu não tenho no meu cluster a ferramenta para fazer a coleta e a verificação do consumo dos recursos computacionais aqui no meu cluster. E para fazer isso, eu preciso do metric server instalado no meu ambiente. O Magic Server é um projeto que faz com que você colete as métricas em tempo real, tanto dos seus pods quanto dos seus nós. Então, com ele você vai ter essa verificação de recurso computacional rodando naquele momento.

**[02:19]** Ou seja, o top nodes, o top pods vai funcionar. Ah, então Fabrício, o Magic server serve para monitorar o cluster Kubernetes? Não, o metric server vai retornar recurso computacional que está sendo utilizado no nó ou no pod, naquele momento, ele não vai armazenar isso e não vai utilizar isso para nada. Para você ter um monitoramento do seu cluster kubernetes verificando a linha do tempo verificando se tem o seu ação pra você ter histórico você precisa de uma ferramenta de monitoramento junto com o cluster kubernetes no caso eu recomendo que você utilize o prometheus que é a ferramenta mais utilizada para esse cenário mas pra você utilizar o prometheus você é a ferramenta mais utilizada para esse cenário mas para você utilizar o prometeu hoje você vai ter que ter um médico que serve rodando no seu crochê cobernet então cai primeiro a base você tem um médico serve instalado no seu ambiente para você verificar com o top no outro top pode o consumo para você você utilizar o hpa horizontal pode alto esquerda que a gente vai falar sobre isso depois e também para você utilizar com as ferramentas de monitoramento então vamos instalar ele aqui no que você cobernece aqui no caso no nosso é cá indica a gente está utilizando nesse momento para fazer instalação eu posso fazer instalação via Helme que a gente vai falar também isso depois ou posso utilizar aqui ó o comando de instalação que eu tenho instalar o metric server.

**[04:05]** Se eu executar aqui, kubectl get pod, eu não tenho nada rodando aqui no default, mas se eu botar aqui novamente, menos n, eu posso colocar aqui o kub system, para verificar aqui. Eu tenho agora aqui o metric server, daqui a pouquinho vai estar rodando aqui Deixa eu verificar aqui novamente Ele ainda está demorando um pouquinho para rodar Ou então A gente tem um outro detalhe muito importante Se eu executar aqui agora Kubectl Top nodes Vamos ver o que acontece Ainda não está disponível deixa eu ver aqui ainda está rodando está demorando para rodar, vamos verificar o que está acontecendo eu vou colocar aqui o metric server e vou verificar aqui com kubectl log opa, logs colocando aqui o nome menos n k cube, system, executo.

**[05:09]** Olha só, na verdade, aí que está a parada. É importante verificar os logs quando demora a levantar o nosso serviço. Deixei aqui de propósito, eu sabia que ia dar esse erro, mas eu queria mostrar para você a importância de verificar ali quando demora, quando não tá rodando. O que que acontece? Ele deu erro aqui por conta do certificado do Cluster Kubernetes, ele não tá conseguindo se comunicar com o Cluster Kubernetes por conta dele não ter ali o certificado. A maneira mais simples de resolver isso aqui é o seguinte, eu venho aqui coloco aqui beleza, eu vou pegar aqui a URL desse manifesto e aí eu vou dar aqui um wget ou poderia fazer aqui o download, sem problema nenhum beleza, vou abrir aqui o VS Code e eu posso adicionar aqui no metric server para ele ignorar o certificado, para ele fazer a comunicação ignorando o certificado.

**[06:11]** Mas, Fabrício, eu quero colocar isso no módulo de produção, rodar corretamente em produção, tendo o certificado. Você vai ver isso no Kubernetes administração, onde a gente fala sobre a administração do cluster. E aí, para fazer com que ele resolva essa situação de comunicação certificado, eu posso adicionar aqui na parte de deployment do metric server, aqui eu tenho tudo que é instalado no ambiente, eu posso vir aqui em em depoimento do método que serve a adicionar aqui um argumento que vai ser o cuba let in security é é certo dessa forma ele vai ignorar ali o tl é certificado e vai fazer a comunicação corretamente. Deixa eu aplicar agora esse cara, kubectl apply menos f, qual é o arquivo mesmo?

**[07:11]** Components, certo? Components, aplico aqui, ele vai fazer aqui a alteração, kubectl get pod menos n, kub system, vamos ver, ainda está aqui rodando, vamos ver aqui o que vai acontecer, cadê, aqui ó, ele está aqui ó, com o novo, com a alteração que eu fiz, vamos ver aqui, já está rodando, e aqui ele está terminando o anterior que nem chegou a rodar então agora se eu pegar aqui ó não crie clube CTL top noves a ele me dá as informações de consumo de recursos ele diz olha quantos cores ou seja é quanto e ciclos de CPU ele tá utilizando nesse momento, o quanto representa em relação a porcentagem do total, ou seja, eu estou utilizando aqui 1% de CPU, quanto de memória eu estou utilizando, no caso aqui 636 megas, no caso representa aqui 3% de memória, eu já tenho aqui a coleta de métricas de recurso sendo feita corretamente no meu cluster.

**[08:26]** Eu posso executar aqui, kubectl, top pod, passando aqui o namespace, chamo aqui o kubesystem. E aí, eu também vou ter aqui o consumo de recurso de cada pod aqui do meu do meu name space cubisystem e aí eu vou ter para qualquer pode que esteja sendo executado no meu cluster kubernetes quanto de cpu ele está consumindo e quanto de memória ele está consumindo certo então é importante você ter o metric serve rodando no teu ambiente kubernetes eu vou colocar ele aí embaixo link aí embaixo para você verificar o repositório adicionar e a flag para você garantir que tem o métrico serve rodando no seu ambiente certo um ponto muito importante aqui uma recomendação que eu vou fazer para você aqui agora é normalmente a gente utiliza aqui no nosso ambiente é o kind ou cá 3D para rodar as aplicações e montar o nosso laboratório aqui especificamente no consumo e reserva de recurso computacional nos recursos aqui do kubernetes eu vou pedir para você fazer esse teste no ambiente de cloud ou no seu ambiente on-premise montando com máquinas virtuais aí você pode utilizar kubadm você pode utilizar qualquer forma de ambiente kubernetes eu não recomendo que se utilize nem o kaiji nem o k3d aqui nesse cenário porque porque como eu estou utilizando

**[10:10]** containers pra rodar aí o meu cluster kubernetes eu não tenho bem definido quanto de recurso computacional tem ali nos meus nodes por mais que ele mostre aqui mas como a gente vai trabalhar com recurso computacional do nosso ambiente, é importante você ter realmente um ambiente que tem muito bem definido isso, ou seja, você vai ter suas máquinas virtuais ou você vai ter ali os seus node pools definidos no ambiente de cloud. Então, aqui, no uso de resource, eu recomendo que você monte um ambiente de cloud ou um ambiente on-premise ah Fabrício, mas eu quero rodar no K3D, tudo bem, mas ele provavelmente não vai ter o mesmo comportamento que a gente vai ter aqui na aula, então se você não quiser utilizar, beleza, acompanhe aqui a aula, mas eu recomendo muito que você faça.

**[11:06]** Beleza? Então, vamos lá ver como trabalhar com resources no Kubernetes.

---

← [Resources - Introdução](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a12-resources-introducao.md) · [Resource Limits - CPU](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a14-resource-limits-cpu.md) →
