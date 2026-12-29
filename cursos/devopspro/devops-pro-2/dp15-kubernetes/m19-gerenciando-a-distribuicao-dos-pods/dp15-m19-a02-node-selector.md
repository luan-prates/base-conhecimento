---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Gerenciando a distribuição dos Pods"
aula: 2
titulo: "Node Selector"
duracao: "15:55"
status: transcrita
conteudo_id: 140
video_id: "05c144d1-d953-4243-9dbc-85811111c1e3"
temas: []
---

# Node Selector

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Gerenciando a distribuição dos Pods](dp15-m19-gerenciando-a-distribuicao-dos-pods.md)

← [Introdução](../m19-gerenciando-a-distribuicao-dos-pods/dp15-m19-a01-introducao.md) · [Node Affinity](../m19-gerenciando-a-distribuicao-dos-pods/dp15-m19-a03-node-affinity.md) →

## Transcrição

**[00:00]** Com o Node Selector, eu utilizo labels no meu nó do Cluster Kubernetes e seletores na especificação do meu pod para exigir que esse pod seja endereçado em algum nó que tenha essa label. Assim como utilizamos com labels selectos em todos os objetos do kubernetes ele é utilizado para especificar que eu preciso que um tipo de nó específico execute esse pod por exemplo digamos que eu tenho aí um pod que vai executar um banco de dados e eu preciso de um hd performático para poder executar esse cara lá no meu nó. Então o que eu faço? Crio uma label lá HDSSD, aí eu especifico no meu pod que esse pod só pode ser executado em nós que tem o HDSSD referente a label que eu criei. Vamos dar uma olhada como isso funciona. Bom, para demonstrar para você o caso do Selector, eu vou utilizar a nossa aplicação, a nossa API como o MongoDB e eu vou colocar um volume nela novamente. Só que eu vou utilizar o HostPath e a gente já sabe que utilizar o HostPath não é uma boa estratégia porque se ele for executado em um nó, ele vai colocar todo o sistema de arquivos, todos os arquivos dentro desse nó.

**[01:29]** E caso aconteça alguma coisa com esse pod e ele for endereçado em outro nó, ele não consegue acessar esses dados e, consequentemente, começa do zero. Não é uma boa abordagem. Mas eu vou mostrar que com o Note Selector dá para contornar isso um pouco, é claro, a gente ganha algumas desvantagens com isso, mas resolve. E eu também vou mostrar aqui uma outra forma de mapear um volume host path no pod sem utilizar o persistent volume e o persistent volume claim. Eu não recomendo utilizar muito isso no dia a dia, porque não fica bem separado ali os conceitos e fica ruim de fazer manutenção. Mas funciona e pode ser que você veja isso em alguns casos e se encontrar, corrija.

**[02:21]** Então vamos lá. Eu vou pegar aqui o arquivo deployment. Aqui, não tem nada referente a volume e eu vou colocar aqui o meu volume vou botar uma choca, volumes, vou colocar aqui mongodata e aqui eu vou botar host path e o path vai ser barra volumes barra mongo db ok e agora eu vou colocar aqui o meu volume mounts meu volume mounts vai estar aqui com mount path eu vou colocar aqui o barra data barra db e vou utilizar o mongo-data.

**[03:13]** Pronto. Assim eu estou colocando a montagem desse volume no diretório correto para persistir os dados no mongo. Lembrando, não utilize essa forma. O correto é um persistente volume clang, criar o volume, tudo certinho, como a gente aprendeu no módulo de volumes. Mas aqui não tem problema utilizar essa forma demonstrativa, sem problema nenhum. Então, vamos lá criar esse cara. Pubctl apply f. Vou colocar aqui a pasta toda no MongoDB para poder criar todos os objetos. Eu tenho ali o cicles, tenho o cest, vou criar ali tudo. Beleza, já criou. E agora eu vou criar a API, porque a API não tem nenhuma alteração.

**[04:18]** alteração, opa, kubectl apply f beleza criando lá a minha API,hada. kubectl get pods o-wide. Agora eu vou ver onde está endereçado esses caras. Deixa eu melhorar aqui. Aqui, ó. Ele está endereçado nesse A37C. Beleza? Vamos agora fazer um teste Pubctl get all Para pegar aqui o service Está aqui Deixa eu abrir agora aqui uma página Pegar ele aqui Barra Swagger Ele abre aqui o Swagger vamos fazer um cadastro aqui, primeiro ver o que ele está listando, tá, que é uma boa, vamos fazer aqui um insert, vou botar aqui produto novo preço 1.200 e agora categoria categoria nova só falta de imaginação mesmo executo aqui beleza listou agora vou listar ele aqui beleza tá aqui listado só que que que vai acontecer se eu deletar esse meu pod aqui já sabe mas vamos lá kubectl init pod

**[06:02]** ctr, delete pod tirar aqui e executar deletei, agora vou listar novamente aí não está no mesmo nó, já mudou e se eu for executar aqui a listagem novamente acho que o pod lá não carregou ainda deixa eu dar uma olhada ctr get pod ainda está criando aqui esperar ele terminar de criar para poder testar já foi, agora vamos executar aqui novamente aqui, foi vazio testar já foi vamos executar aqui novamente e aqui ó foi vazio então novamente aconteceu aquele mesmo problema de tá utilizando o hostpath endereçar em um outro nó depois que o primeiro pod morre e eu perder os dados mas utilizando o node selector eu consigo contornar esse problema mas a primeira coisa que eu tenho que fazer é colocar uma label no nó que eu vou utilizar para colocar o mongodb então vamos lá que que eu vou fazer vir aqui kubectl get nodes qual foi aquele nó que nós utilizamos primeiro se não me engano foi esse aqui 37c se não me engano foi esse vamos utilizar esse de qualquer forma cubicpl label node aí eu coloco aqui o nome do nó e eu vou colocar a label, vou colocar aqui, sei lá, database igual mongodb

**[07:58]** e aí vai aqui ó adicionou a label nesse nó, para confirmar vou executar aqui describe node aqui ó tá de boa descrição do meu nó se eu vier aqui em cima eu consigo ver as desse nó deixa eu subir um pouquinho mais aqui ó, database mongodb. Eu tenho outros que também fazem parte do serviço de nuvem, aqui ó, falando que utiliza o OS Linux, tem aqui uma porrada que eu posso utilizar, o Kubernetes OS Linux, Scaleway, alguns dados do Scaleway, consigo aqui ver várias coisas referentes a esse nó, tudo marcado em label, que eu também poderia inclusive utilizar qualquer um desses labels aqui no node selector, mas no caso eu vou utilizar aqui o database igual a mongodb, beleza, como eu coloquei a label depois que esse nó foi criado, depois que esse nó foi criado depois que esse pod foi criado não vai acertar ele nesse momento vir aqui ó get nodes não é get pods e ele vai estar no mesmo local ó wide ele vai estar no mesmo local aqui, no 276 mas agora eu vou primeiro mudar o meu deployment e vou adicionar aqui, vou adicionar logo aqui embaixo node selector

**[09:40]** e vou colocar database mongoodb e agora eu vou atualizar o ctr apply f mongodb deployment vou mudar ele, kubectl get pods, ah lá, ele está terminando, já agendou o outro, eu enderecei que ele endereçou assim que foi criado vamos testar agora aplicação aqui e ver o que acontece o zack a ela realmente esse nó aqui ó meu dado tá aqui então que que vai acontecer se eu deletar novamente esse pode o pubctl limite pode e a deleitei mas eu vou dar um get wide novamente, está indo de novo para o mesmo nó.

**[11:06]** Esse pode está indo de novo para o mesmo nó. Ele está sendo endereçado no mesmo nó. Por quê? Porque eu coloquei o node select. Se eu colocar essa mesma label em um outro nó, ele vai ficar alternando entre esses dois. Mas, no caso aqui, eu quero colocar apenas em um. Por quê? Para eu poder garantir que eu vou sempre ser endereçado naquele nó e o meu dado sempre vai estar nele você pode utilizar essa abordagem para colocar as suas aplicações utilizando banco? Não recomendo, você pode mas eu não recomendo, por quê? Porque ganha uma afinidade muito forte com esse nó. E caso aconteça qualquer coisa com esse nó no cluster, você perde o seu banco.

**[11:52]** Porque você não tem mais um nó que atenda àquela regra do Node Select. Você ganha a possibilidade de colocar o banco de dados rodando no seu cluster kubernetes de uma forma muito performática porque ele está escrevendo diretamente no disco do nó do cluster então o I.O. ali é bem rápido é praticamente como se fosse a máquina real né se tivesse executando uma máquina instalada, mas você perde essa resiliência da sua aplicação. Então, não utilize essa estratégia, a não ser que você saiba realmente o que você está fazendo. Eu não recomendo fazer dessa forma.

**[12:39]** Agora o que eu vou fazer? Eu vou retirar essa label do meu Node. Agora o que eu vou fazer? Eu vou retirar essa label do meu node. Kubectl get nodes. Está aqui, esse aqui. Kubectl label node. E vou pegar aqui, database-. Aí eu vou estar retirando a label olha lá, tirei a label, pubctl describe node olha lá eu tenho o meu no aqui sem a label, o que que vai acontecer se eu agora deletar esse pod? Ele não vai ter para onde ir, não vai ser agendado em vai ficar pendente o tempo todo porque não tem onde agendar ele não tem onde executar ele para ser executado no cluster kubernetes um nó com label. col.ctr get pods Olha lá, está pendente.

**[14:08]** Vou virar aqui, col.ctr describe pod Está lá. Falando que não consegue encontrar nenhum nó que tenha esse node selector aí para funcionar o que eu vou ter que fazer? vou ter que retirar o node selector ou colocar esse label em algum nó eu vou tirar aqui esse node selector opa salvo aqui e vou dar um apply. kubectl apply f mongo deployment Beleza.

**[15:02]** FUB CTL. Get pods. Está rodando novamente. Só que vamos ver aqui. Não necessariamente ele está lá naquele nó que eu preciso. Por acaso ele está. Deixa eu deletar aqui. FUB CTL. Get pods. Deletou, wide, olha lá, já não está mais. Se eu executar esse cara agora, se eu voltar lá na minha API, fazer um refresh aqui, um get, está lá sem um dado de novo. Então é assim que eu trabalho com o node selector, adicionando a label nos meus nós ou aproveitando as labels que já fazem parte e eu vou colocando os selectors no manifesto do meu pod.

---

← [Introdução](../m19-gerenciando-a-distribuicao-dos-pods/dp15-m19-a01-introducao.md) · [Node Affinity](../m19-gerenciando-a-distribuicao-dos-pods/dp15-m19-a03-node-affinity.md) →
