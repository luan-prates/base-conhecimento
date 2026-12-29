---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Os elementos básicos de um deploy no Kubernetes"
aula: 5
titulo: "Deployment"
duracao: "18:40"
status: transcrita
conteudo_id: 102
video_id: "d094e9aa-cd6e-4cda-ad81-fcd6da7b39b5"
temas: []
---

# Deployment

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Os elementos básicos de um deploy no Kubernetes](dp15-m07-os-elementos-basicos-de-um-deploy-no.md)

← [ReplicaSet](../m07-os-elementos-basicos-de-um-deploy-no/dp15-m07-a04-replicaset.md) · [Introdução](../m08-entendendo-services/dp15-m08-a01-introducao.md) →

## Transcrição

**[00:00]** Como você viu, o replica set não gerencia as versões. E para isso eu tenho o deployment. O deployment é um outro objeto que eu preciso ter no meu processo de entrega da minha aplicação no Kubernetes. O deployment é responsável por gerenciar o replica set. Então começa a entender que existe uma cascata aí. Você tem os pods que estão executando os containers, você tem o replica set que é o que gerencia os pods e você tem o deployment que é o que gerencia o replicaset. Então vamos dar uma olhada agora como é que funciona meu processo de entrega utilizando o deployment. Bom, então agora eu vou criar aqui o meu e-mail deployment.yml e a estrutura é aquela que você já conhece kind deployment beleza metadata vou utilizar aqui name, meu primeiro deployment meu primeiro deployment spec e agora vou fazer a especificação do deployment selector match labels app labels

**[01:48]** app exemplo aqui template metadata copio aqui também vou colocar aqui labels, coloco aqui e agora pe maior, barra, index, color, no caso aqui eu vou colocar o blue. a estrutura aqui deixa eu até comparar aqui é praticamente a mesma coisa deixa eu tirar o réplica utilizei no vídeo anterior mas aqui ó é igualzinho o Fabrício não tem nenhuma inclusão aí em relação ao réplica 7 não porque o depoimento ele intrinsecamente vai criar o replica 7 e a gente vai ver agora quando executar aqui o kubectl apply f meu primeiro deployment

**[03:37]** aí criou, vou executar aqui kubectl get pods igualzinho e cria aqui ó no primeiro deployment bota um hash aqui de pod para nomear meu ready, também posso ver meu deployment aqui ó eu tenho aqui os dados também do meu deployment, Aqui, no caso, a quantidade de pods que eu tenho, que eu quero e quantos estão prontos. E aqui eu tenho quantos estão up to date e available. Para ver mais mais descrições do meu deployment mesma coisa clubectl describe deployment meu primeiro deployment especificação dele o nome namespace a quantidade de réplicas que eu queria, que eu quero, quantos estão atualizados, total, available, unavailable, e aqui a gente vai ver mais detalhes lá na frente.

**[05:18]** E aqui, os status e os eventos referentes ao deployment. E aqui a gente pode fazer aquele mesmo teste que fizemos antes. aqui, cubectl port forward pod, opa, piquei aqui o pod, 8080, 80, beleza, deixa eu abrir aqui, deixa eu abrir, tem uma outra tela aqui, qual roxa, olha, beleza, pode estar funcionando, mesma coisa que antes, mas agora a gente vai testar aqui a resiliência, get pod, cubctl, get pod, agora cubctl, get pod, olha lá, acabei de criar, acabou de criar um pod novo, porque eu deletei o anterior, então a resiliência,ência mesma coisa vamos ver agora a escalabilidade CTL, Scale, no caso que eu vou mudar né que é on deployment que eu tô fazendo meu primeiro deploy e aqui replicas botar 20

**[07:12]** mctl scale deployment meu primeiro deployment, beleza mctl get pods criando aqui os meus pods novamente uma coisa muito legal também deixa eu tirar aqui só para ficar melhor a visualização posso executar aqui ctrl, get pods colocar aqui o, para mudar o output colocar aqui ó, wide aqui que interessante ele me dá mais detalhes sobre o pod além daqueles dados que ele me mostrava ele mostra o ip e o nó em que esses pods se encontram. No caso aqui eu tenho um cluster com três nós. Então ele me mostra aqui onde cada um tá rodando. Isso aí é só para vocês verem as possibilidades com o get pods. Mas beleza, então aqui a escalabilidade eu também tenho. mesma coisa que eu fiz antes deixa eu fechar aqui e eu posso fazer aqui ó mesma coisa vir aqui ó é por isso colocar aqui eu botei 21 botar 10 vou botar 25 vou aumentar agora eu venho aqui ó CURVE CTRL APPLY meu primeiro decline eu consigo aqui, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25.

**[09:16]** 25 réplicas rodando lá no meu cluster Kubernetes. Então beleza, escalabilidade aqui eu já vi que tá funcionando de boa. O que eu vou fazer agora é testar a atualização do meu pod. Eu vou alterar aqui o green, beleza? Cpl apply f meu primeiro deployment. Executo e agora vou dar um aqui olha que interessante ele começa o processo de troca dos meus aqui aqui, está terminando alguns criando novos enquanto outros estão rodando e olha lá, está fazendo a troca para mim já fez a troca encerrou todos os antigos e criou novos aqui, eu tenho só pods novos sendo executados então, eu vou conferir agora qual container que ele 8080 80 o time de beleza conferir a tá com minha página aí certinho um ruim ou seja ele fez para mim todo o processo de atualização vamos dar uma olhada como é que ficou o replica 7 com essa brincadeira toda.

**[11:07]** Opa, kubectl get replica 7. Olha que interessante, eu tenho aqui dois replicas sete esse aqui é o primeiro ó que tem mais tempo com a versão um e esse aqui é o novo que eu tenho a versão green esse aqui versão um versão blue e esse aqui versão green o nome do primeiro CTR get get não describe replica set olha lá esse aqui utiliza como imagem o blue mostra aqui os eventos mas ele está rodando com o blue vamos dar uma olhada no outro. Describe réplica 7. rodando a minha imagem com o Win. Eu tenho dois replicas sets agora, só que apenas um tá ativo, tá? Com os meus pods rodando. Isso tudo por quê? Porque o deployment guarda os replicas sets pra poder ter um gerenciamento de versão. Pô Fabrício, cê tá dizendo então que eu consigo ver as versões anteriores do do do que

**[12:47]** eu alterei? Sim e não só isso, você consegue fazer um rollback. Cube CTR, rollout, opa, rollout, History deployment Deixa eu pegar aqui meu primeiro deployment Opa! Meu primeiro deployment Aqui, ó, ele me mostra as duas versões que eu tenho no meu deploy Pô, então eu posso voltar atrás? Posso voltar para a revisão 1 de boa? Pode, claro Tube CTL Fallout Opa! então eu posso voltar atrás posso voltar para revisão de boa pode claro clube ctl o alto o pa o alto ando de apoio os pods, ele está fazendo a troca novamente, encerrando os pods antigos e criando outros novos já fez a troca para mim, se eu vier aqui agora, kubectica set olha lá, mudou o meu réplica set ativo é o mais antigo, olha lá o interessante é que ele não criou um réplica set novo, ele aproveitou o antigo, por quê? Porque eu fiz um rollback eu dei um undo eu voltei a versão anterior então o deployment gerencia essa troca entre os replicas 7 se eu der uma olhada aqui ó esse cara aqui é opa

**[14:36]** se eu olhar esse cara aí é o que tá lá rodando a minha imagem do e se eu pegar um desses pode ser tão rodando agora ctr port forward pod 80 tá lá rodando com blue pô Fabrício, quero mudar de novo quero botar lá pro green, não tem problema é só alterar novamente mas agora a gente vai fazer com linha de comando o primeiro depois o meu depoimento bota o meu tem igual pegar aqui o nome da imagem certinho gerou, kubectl get pod, trocando de novo, eu posso aqui, kubectl get réplica 7, voltou lá no meu antigo voltou aqui o meu antigo não o meu segundo época 7 e daqui até Ah, ele está com as revisões.

**[16:49]** No caso, ele está com a 3 e a 4. Porque quando ele dá o undo, ele não volta para 1. Ele pega o estado da 1 e coloca em uma versão seguinte. No caso, a 3 seria o meu undo. seguinte, no caso a três seria o meu e o quatro é o que eu adicionei agora voltando a versão com o então aqui você viu como criar o corretamente utilizando os objetos corretos pra que você consiga ter escalabilidade, resiliência e uma gestão das atualizações do seu container, do seu pod. Um ponto muito importante aqui, para acessar a página do Nginx aqui alterada com o fundo azul, com o fundo verde, eu tive que utilizar o kubectl port forward, onde eu abro lá um bind de portas entre o meu pod e a minha máquina local.

**[17:45]** Mas isso não é eficiente no dia a dia. Eu preciso de um mecanismo que exponha isso para mim no meu cluster, seja internamente quanto externamente. Eu preciso conseguir acessar esses serviços dos pods não utilizando port forward. Não faz sentido. Também não posso utilizar o IP do pod, porque o pod é efêmero ele nasce e morre muito rápido e eu vou perder ali a referência do IP, porque esse IP pode trocar porque um pod morreu vai nascer outro e o IP não vai ser sempre o mesmo então eu preciso ter um objeto que cuide disso pra mim que faça não só a exposição dos pods, mas também faça o balanceamento. Eu preciso de um mecanismo de e pra isso nós vamos aprender no próximo vídeo como utilizar os no Kubernetes.

---

← [ReplicaSet](../m07-os-elementos-basicos-de-um-deploy-no/dp15-m07-a04-replicaset.md) · [Introdução](../m08-entendendo-services/dp15-m08-a01-introducao.md) →
