---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Primeiros passos"
aula: 13
titulo: "Services ClusterIP - Prática"
duracao: "08:43"
status: transcrita
conteudo_id: 650
video_id: "e6c3c5d7-f278-45f5-85b8-089798156693"
temas: []
---

# Services ClusterIP - Prática

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Primeiros passos](dp06-m03-primeiros-passos.md)

← [Services ClusterIP - Introdução](../m03-primeiros-passos/dp06-m03-a12-services-clusterip-introducao.md) · [Services Nodeport - Introdução](../m03-primeiros-passos/dp06-m03-a14-services-nodeport-introducao.md) →

## Transcrição

**[00:00]** Para criar o service do tipo Cluster IP, ou para criar qualquer service, eu vou voltar lá para o meu arquivo de manifesto, no caso aqui no deployment, e eu vou adicionar aqui o objeto service junto com o deployment. Então eu vou colocar aqui três traços e vou criar um outro manifesto. E ele vai seguir a mesma estrutura aqui, API version, kind, metadata, spec e por aí vai. Então, eu vou vir aqui, API version. No caso aqui, ele vai ser V1. Vou botar aqui também o kind, que vai ser... Opa, kind. Certo? Que no caso aqui vai ser o service. Vou botar aqui o metadata no caso botar aqui o name dele que vai ser web color certo e agora eu vou botar a especificação a especificação é justamente o que que eu vou expor quais os pods que eu vou expor e quais portas eu vou expor também.

**[01:06]** Já que eu vou trabalhar aqui selecionando pods, vou selecionar as réplicas de alguns pods para expor, o que eu vou ter que colocar aqui? Qual é a forma que um objeto do Kubernetes interage com o outro? É utilizando selectors. Então então que que eu vou fazer aqui vou declarar o meu selector e aí o selector ele tem que ser igual aqui com os pods que eu quero expor né tem que pegar as labels dos pods que eu quero realmente expor que no caso aqui é o app web e aí eu coloco aqui beleza o app web e agora que eu já selecionei quais pods que eu vou expor, eu vou especificar aqui também as portas, então eu vou colocar aqui o port e vou definir aqui as portas que eu vou expor.

**[01:58]** No caso, eu vou botar aqui a porta 80, que é a porta padrão do HTTP, porta 80 né que a porta padrão do http vou botar aqui também o target porte que é a porta que vai ser utilizada do meu pode né no caso aqui é a porta 80 também então o porte ele define qual porta eu vou expor do meu serviço o target porte é qual vai ser a porta que eu vou redirecionar a chamada para o pod. Ou seja, vai bater na 80 no service e vai ser redirecionada para 80 do meu pod. Então, beleza. Poderia até retirar aqui o target port, mas eu vou deixar ele aqui. Certo? Aqui no caso, eu vou botar o name, que vai ser o nome do meu service, ou melhor, da minha porta aqui, que no caso vai ser HTTP.

**[02:49]** E eu posso colocar também aqui o protocolo, que vai ser o TCP. Eu poderia trabalhar com TCP, UDP e o SCTP, como diz aqui no próprio autocomplete. O default é o TCP, vou deixar aqui o TCP. Poderia colocar outras portas aqui, caso minha aplicação também utilizasse? Poderia, eu ia colocar aqui https caso precisasse por aí vai, mas aqui no caso é realmente só a 80 certo? E outra coisa que eu tenho que definir aqui é o type, no caso aqui o type como ele é o cluster ip, eu poderia não colocar, porque por padrão ele cria o cluster ip, certo? Então agora o que eu vou fazer? kubectl apply-f e aí eu venho aqui em deployment, aí ele vai criar aqui o meu service, se eu vir aqui agora kubectl get pods eu tenho aqui os meus pods rodando se eu vir aqui kubectl get service ou svc tanto faz certo ele vai mostrar aqui ó que ele tem o service agora criado web caller e aí ele me mostra aqui o ip interno o IP externo que ele não casa que a gente não tem gente vai ver isso depois e aqui a porta que tá sendo utilizada agora vamos fazer um teste com esse cara é primeiro eu vou fazer o seguinte eu vou criar aqui um pode não vou criar um naked pode aqui um pode sem gerenciamento via linha de comando mesmo vai ser aqui um pod de troubleshooting só para gente verificar aqui testar conexão com esse nosso deployment agora aqui o webcaller

**[04:35]** então para fazer isso para criar um naked pod onde eu consigo entrar com o terminal interagir dentro do cluster kubernetes, eu vou executar aqui o kubectl run e aí eu vou colocar o nome dele aqui de prompt, certo? e vou botar aqui também a flag it porque eu vou entrar em modo interativo, habilitando tty e agora eu vou definir aqui a imagem que vai ser a imagem do ubuntu, e aí depois eu tenho que definir também que eu vou definir aqui a imagem que vai ser a imagem do o bom e aí depois eu tenho que definir também que eu vou utilizar aqui o barra bem barra best é muito parecido com o doc container um quando eu quero entrar em modo interativo só tem que definir que a imagem com a flag tal mas eu assim que executar o que ele vai fazer aqui ele vai começar a criar esse pod lá no meu cluster Kubernetes.

**[05:27]** Olha lá, já criou. Inclusive, se eu vir aqui agora, cadê? Vamos lá. Tube CTL, get pods. Eu tenho aqui o pod prompt aqui rodando. E agora eu posso fazer aqui um teste fazendo uma chamada, utilizando o call ali, chamando o endpoint. Se eu quisesse aqui acessar qualquer um desses podes sozinho individualmente eu conseguiria eu posso ver aqui ó e executar aqui ó o comando kubectl get pods botando aqui menos o wide e aí eu consigo aqui pegar o ip do meu pod aqui dos pods então eu poderia pegar aqui por exemplo esse aqui certo e executar aqui um curl, ah não rodar aqui primeiro a instalação do curl e aí aqui ele vai fazer o processo beleza deixa ele terminar ok então agora se eu vir aqui curl http:// e colocar aqui o IP do pod e executar, ele pega e aí ele me mostra aqui qual é o cara que processou aqui, no caso, a instância do pod, que tem o final aqui 4p2mc.

**[06:58]** Se eu pegar aqui, 4p2mc. Só que esse cara, eu fiz a chamada diretamente no pod né e eu não posso fazer isso porque além de não conseguir distribuir a carga entre todas as réplicas eu tô chamando pelo IP e não é uma boa prática utilizar aqui IP no kubernetes ou quando você tá trabalhando com containers porque conforme ele vai diminuindo aqui, aumentando o número de réplicas, os containers vão morrendo, esses IPs vão mudar e eu vou perder a referência, não vou conseguir me comunicar. Mas, como eu criei aqui o meu service, eu criei aqui o service que vai ser esse ponto de comunicação, eu posso vir aqui e executar kubectl get service certo para pegar aqui o meu serve-se e novamente eu não vou utilizar o ip eu vou utilizar aqui vou utilizar aqui o nome do meu certo ele vai conseguir resolver para mim então você vê aquira, webcolor. Opa, vai ser a que dá certo, né?

**[08:05]** Vou botar o clou na frente. Executo. Olha lá. Ele já conseguiu ter o retorno. E olha só o que é legal também. Se eu executar de novo, olha lá. Não foi o mesmo pod que processou a primeira requisição. Ou seja, ele vai distribuindo ali entre as réplicas, ele vai fazendo o balanceamento de carga. Então, quando eu utilizo o SERS Cluster IP, eu tenho uma comunicação interna com as minhas réplicas, junto com o balanceamento de carga aqui dentro do Cluster Kubernetes.

---

← [Services ClusterIP - Introdução](../m03-primeiros-passos/dp06-m03-a12-services-clusterip-introducao.md) · [Services Nodeport - Introdução](../m03-primeiros-passos/dp06-m03-a14-services-nodeport-introducao.md) →
