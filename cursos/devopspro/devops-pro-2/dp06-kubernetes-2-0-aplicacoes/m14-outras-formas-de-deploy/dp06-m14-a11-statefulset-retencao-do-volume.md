---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Outras Formas de Deploy"
aula: 11
titulo: "StatefulSet - Retenção do Volume"
duracao: "08:34"
status: transcrita
conteudo_id: 820
video_id: "3da28acf-34b6-432a-b5c5-5fb30fd06b8a"
temas: []
---

# StatefulSet - Retenção do Volume

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Outras Formas de Deploy](dp06-m14-outras-formas-de-deploy.md)

← [StatefulSet - Prática](../m14-outras-formas-de-deploy/dp06-m14-a10-statefulset-pratica.md) · [Headless Service](../m14-outras-formas-de-deploy/dp06-m14-a12-headless-service.md) →

## Transcrição

**[00:00]** Você já viu como é que o Statefulset trabalha, mas vamos dar uma refinada aqui, entender como é que a gente pode ajustar alguns recursos. A primeira coisa que eu quero te mostrar é a retenção de volume. Por que isso? Se a gente olhar aqui, Kubectl, Get Pods, os nossos pods estão rodando e cada um está vinculado aqui a um volume. Deixa eu atualizar aqui. Eu tenho aqui o meu volume, cada um deles tem um volume, se eu vir aqui agora e diminuir a escala desse meu stateful set, diminuir aqui o número de réplicas de 10, botar por exemplo, deixa eu aumentar aqui um pouco, mas botar aqui de 10, colocar aqui 8, vou botar aqui 6, vai, vou diminuir aqui um pouco mas botar aqui ó de 10 colocar aqui é 8 bota aqui seis vai vou diminuir aqui um pouquinho e se eu atualizar aqui que que vai acontecer ele vai diminuir o número de réplicas certo ele vai diminuir aqui para 6 mas os volumes que foram criados ali para os Statefulsets eles vão estar aqui ó ainda disponíveis eles vão estar aqui criados para poder ser utilizado depois caso eu aumente aqui a escala e isso acaba me gerando o custo porque eu vou ter um volume que não está sendo utilizado. Tudo bem que quando eu estou escalando, quando eu escalar novamente, eu já vou ter um sistema de arquivo bake pronto ali. Então, a inicialização do meu pod não vai começar do absoluto zero. Mas mesmo assim, isso me gera custo, porque eu estou tendo ali um custo com relação ao meu volume, certo?

**[01:49]** Então, junto com a criação do StatefulSet, eu posso criar aqui, eu posso adicionar um comportamento onde eu defino aqui a retenção do volume. aqui a retenção do volume então aqui ó junto no meu statefulset eu posso colocar aqui o persistent volume claim retention policy a política de retenção do meu volume e aí eu posso criar para dois tipos de cenários diferentes eu posso definir quando ele tiver escalando ou seja quando ele aumentar e diminuir o número de réplicas e aí eu posso definir duas ele estiver escalando, ou seja, quando ele aumentar e diminuir o número de réplicas, e aí eu posso definir duas regras de retenção. Eu posso manter aqui para ele fazer o retain, para ele manter a retenção, ou eu posso deletar. O RETEN é o default, porque quando eu diminuo a escala, ele vai manter o meu volume.

**[02:50]** Então, o RETEN é o default. O DELETE, toda vez que eu diminuir a escala do meu Stateful Set, quando eu diminuir o número de réplicas, ele vai deletar os volumes também. Então, se eu colocar aqui dessa forma, eu vou ter um outro comportamento. E eu posso colocar também aqui o when delete, certo? O when delete é quando eu deleto o stateful set. Quando você está trabalhando com o stateful set e você elimina ele, pode ser que você queira colocar aqui uma regra de retenção. Para quê? Para você garantir um backup depois e você depois excluir isso manualmente. Então, cara, aí vai da política da aplicação que você está trabalhando se você vai colocar o delete ou o retain.

**[03:38]** Mas vamos ver esse cara funcionando aqui agora. Eu vou aumentar aqui o número de réplicas de novo pra 10 certo vou fazer o seguinte vou botar aqui 12 certo e vou atualizar e vai criar mais volumes aqui pra mim então vem aqui o dom a pai é executa que de novo cubicetl get pós ele vai criar aqui pra mim lembrando que ele vai fazer isso sequencialmente né e vai ser conhecê-lo mente fazer aqui a alteração aí vai iniciar isaac todos os meus pode não vai demorar aqui um pouquinho deixa eu botar aqui né para ficar melhor cubctl get pode certo ele vai começar a estar e ó 01 aqui ó o 10 né ele tá colocando aqui o 10 e aí vai até o 11 na pede zero até o 11 que vão ser os 12 aqui ó ele já começou aqui ó tá com o init beleza né ele já tá inicializando aqui tal a la Olha lá, ó. Inicializou.

**[04:45]** Vamos ver. Olha lá. Show de bola. Já está rodando. Então, vem aqui. Atualizo. Vamos ver o que vai rolar. Ele vai ter todos aqui para mim. Aqui, ó. Tem mais dois volumes criados. Ele reaproveitou aqui o que já estavam rodando. E agora eu vou fazer o seguinte. Eu vou vir aqui e vou botar seis réplicas e aí por padrão o que que tava acontecendo ele mantém mantinha aqui o os volumes na ficava que eles desvinculados do crush mas eles estavam aqui vamos ver o que que vai acontecer aqui agora eu vou executar aqui de novo o apply beleza vou botar aqui o get pod e agora vamos ver aqui ó ele começou a encerrar e vamos ver aqui o que que vai acontecer com os volumes vamos ver aqui ó e ele começou a tirar aqui, mas se você reparar, ele não está simplesmente tirando o vínculo, ele está deletando.

**[05:52]** Por quê? Porque eu botei a retenção do volume com o retention policy para ele realmente deletar. Então eu botei aqui, olha lá, só seis volumes. Então eu vou ter aqui, olha lá, só seis volumes. Olha lá, beleza. E aí, só para a gente ver melhor, vamos dar uma olhada aqui em tudo que é criado. Kubectl get persistent volume claim. Eu vou ter aqui os persistent volume claims de cada um dos meus volumes na aqui que está sendo utilizado pelos podes e se eu vir aqui o clube ctr get persistente volume ele vai ter aqui também o persistente volume então ele cria dinamicamente baseado no template, no volume claim template.

**[06:46]** Você vê que ele cria aqui dinamicamente. Ele bota o nome do volume mais o nome do pod. E aí você vê a vantagem do uso do StatefulSet, porque eu tenho uma previsibilidade na nomenclatura de tudo. Aqui, o persistent volume claim. O persistent volume vai criar aqui randomicamente o nome mas aí não tem problema porque o vínculo é feito aqui no presente volume clã então você vê que com o statefulset eu tenho muita preocupação em relação ao estado dos meus objetos também no cluster kubernetes tudo tem uma previsibilidade certo mas até agora a gente viu a previsibilidade em relação ao nome das réplicas a gente viu também em relação aqui o volume falta um elemento muito importante que é a parte de serviço porque se eu olhar aqui eu viro aqui kubectl get all, vira aqui, ele vai mostrar para mim o meu serviço, e eu já mostrei para você que ele vai funcionar aqui, eu vou acessar todas as réplicas, beleza, deixa eu abrir aqui, beleza, ele vai funcionar aqui, fazendo balanceamento e tal, mas eu quero ter também a previsibilidade de endereço.

**[08:08]** Todos os meus pods precisam ter um domínio próprio para eu poder acessar, porque algumas aplicações, principalmente quando a gente escala banco de dados, eu preciso ter esses endereços bem definidos. Então agora a gente vai ver justamente como definir o service para cada pod, ou melhor, para definir um domínio para cada um dos meus pods para eu poder acessar de modo fixo.

---

← [StatefulSet - Prática](../m14-outras-formas-de-deploy/dp06-m14-a10-statefulset-pratica.md) · [Headless Service](../m14-outras-formas-de-deploy/dp06-m14-a12-headless-service.md) →
