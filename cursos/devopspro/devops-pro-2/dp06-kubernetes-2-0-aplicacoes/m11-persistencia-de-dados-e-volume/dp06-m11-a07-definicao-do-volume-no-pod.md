---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Persistência de Dados e Volume"
aula: 7
titulo: "Definição do Volume no Pod"
duracao: "09:33"
status: transcrita
conteudo_id: 762
video_id: "c7b00dfa-c276-4986-8f12-39852fe295de"
temas: []
---

# Definição do Volume no Pod

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Persistência de Dados e Volume](dp06-m11-persistencia-de-dados-e-volume.md)

← [Storage Class](../m11-persistencia-de-dados-e-volume/dp06-m11-a06-storage-class.md) · [Momento de prática](../m11-persistencia-de-dados-e-volume/dp06-m11-a08-momento-de-pratica.md) →

## Transcrição

**[00:00]** Bom, show de bola. Então, você agora entendeu o que é um volume, você entendeu o que é o persistent volume, o que é o persistent volume claim e o que é um storage class. Os elementos que fazem você trabalhar com o sistema de arquivo e persistência de dados no Kubernetes. Mas como é que eu faço para vincular esse cara lá no meu pod? Como é que eu mapeio esse volume no sistema de arquivos lá do meu container? Isso você vai fazer na declaração do seu pod, que normalmente você vai fazer quando você cria o manifesto do seu deployment ou também das outras formas de deploy que você vai ver aqui também no nosso curso de Kubernetes. Mas eu quero mostrar para você agora as duas formas que você vai ver aqui também no nosso curso de Kubernetes. Mas eu quero mostrar para você agora as duas formas que você vai ter de fazer quando você vai utilizar um volume fixo, criado manualmente, e um volume dinâmico.

**[00:57]** Então, vamos lá. Primeiro, eu quero mostrar para você um pod usando volume estático. É importante o seguinte. Isso aqui é um exemplo de manifesto. Estou mostrando para você como funciona mais ou menos a estrutura. Esses caras aqui não estão vinculados entre si. Não fazem parte de uma solução única. A gente vai fazer isso depois. Mas agora eu só quero que você veja o manifesto, o que muda em relação à definição aqui do pod. forma mais genérica porque o pode ele pode ser declarado utilizando de pormen utilizando o stateful set e outros elementos que você vai ver aqui também eu quero que você fique é vinculado só a declaração do pode aqui basicamente você quiser colocar um depoimento você vai pegar que os os pec vai colocar no template vai funcionar é como você já fez aqui junto comigo.

**[02:08]** Aqui no caso é um exemplo genérico, essa imagem não necessariamente existe, mas aqui eu tenho a criação do pod. não pode né daqui até aqui na você já viu comigo você já viu como fazer na declaração da imagem a declaração do nome do container ou momento você coloca aqui a porta também que vai ser utilizada na e por aí vai o rio se requesta esse limite por aí vai aqui embaixo já é novidade aqui eu tô montando um volume em um diretório específico aqui do meu container aqui no caso eu estou criando aqui um volume um diretório apontando para o volume pra um diretório aqui mynfsdata mas poderia ser por exemplo um diretório data um diretório app e por aí vai.

**[03:07]** O que você colocar aqui vai ser o diretório onde esse volume vai ser mapeado no seu container. Se você reparar aqui, a definição aqui, o volume mount, ele está vinculado ao container. Aqui embaixo eu tenho a declaração de uso do volume, onde eu estou declarando o quê? Que eu estou utilizando o volume do tipo NFS. Eu estou utilizando aqui o NFS. Então, aqui o que vai acontecer? Como é que funciona esse desenho aqui? Essa criação, é importante você entender que é uma criação estática.

**[03:53]** Eu estou criando aqui, estaticamente, esse volume. Todo esse processo, ele foi feito de forma, como a gente viu, manual. Eu estou criando manualmente aqui esse volume. Então, em algum momento, eu peguei um servidor NFS e criei o volume. Criei lá o meu diretório manualmente. Aí aqui, eu criei o meu persistent volume, também manualmente. E aí o meu pod vai vincular diretamente aqui ao persistent volume. Aqui eu não necessariamente tenho a criação do meu persistent volume claim. Essa criação aqui estática, manual, onde eu fiz tudo manualmente.

**[04:46]** Então toda a administração vai ser feita por mim manualmente. Eu tenho também a forma dinâmica, né? Dinâmica de fazer aqui a criação do meu volume. E aí, o processo é diferente. O que vai acontecer? Na hora que eu definir o meu pod, eu vou ter também aqui o meu persistent volume claim, que vai ser criado, na verdade eu vou criar esse cara aqui primeiro, o persistent volume claim, vinculado ao meu storage class, deixa eu botar aqui menor, vinculado ao storage class, e aí esse storage class vai criar um persistent volume, que vai criar aqui um volume certo que vai ser criado aqui tudo isso de forma dinâmica e aí como é que eu faço para criar isso no meu pode para declarar isso não pode é a estrutura é parecida certo então eu vou ver aqui ó pode dinâmico dinâmico. E é mal certo e aqui eu vou pegar o meu exemplo de uso não meu manifesto a estrutura que a mesma não vou criar aqui o meu pode e eu vou ter aqui a declaração do meu container com o volume mount colocando aqui o mount path que vai ser o diretório que eu vou utilizar o nome do volume que eu declarei aqui e repara que aqui é uma forma um pouco mais abstrata né de saber ali qual o volume aqui eu tô colocando que eu tô trabalhando com o volume específico, com NFS, eu botei o nome do server, botei o path,

**[06:27]** botei todos os parâmetros ali do volume que eu estou utilizando. E no dinâmico, não, eu coloco o persistent volume claim. Então, além dele ser um módulo dinâmico, eu consigo abstrair um pouco mais o volume aqui em relação à declaração. Porque, ah, putz, qual é o tipo de volume que eu estou utilizando? Aqui você não consegue saber. Você só consegue saber indo lá no persistent volume claim. Dá para fazer aqui o uso do volume estático dessa forma, utilizando o persistent volume claim? Dá. Dá para fazer dessa forma aqui também. Mas, normalmente, quando o volume é estático, é feito manualmente, a gente declara dessa forma, mas nada impede você criar um persistente volume claim, apontar para um volume criado estaticamente e vai funcionar da mesma forma, certo?

**[07:27]** mesma forma certo mas normalmente quando a forma estática é feita da outra forma que eu mostrei e aí o fluxo é basicamente esse aqui onde eu tenho pode vincular daqui ao pvc ao histórico é ao pv e ao volume certo então é importante você saber essas formas de definição do volume dentro do seu pódio. Lembrando o seguinte, ponto muito importante também, esse vínculo aqui do meu pódio, ele é criado individualmente, é criado aqui no meu container. Pô, Fabrício, dá para eu pegar então esse mesmo volume que está mapeado aqui nesse container, pegar então esse mesmo volume que está mapeado aqui nesse container colocar num outro container que eu criei aqui dessa forma aqui né sei lá o nome é app e botar aqui uma imagem xpto mapear aqui um volume sei lá num barra app da vida dá dá pra fazer isso aqui inclusive, quando a gente trabalha com pattern sidecar isso é muito comum, lembra que eu falei lá atrás que o pod ele tem aqui o compartilhamento entre os containers quando eu tenho aqui dois containers quando eu tenho aqui um container, quando eu tenho aqui um container, quando eu tenho aqui outro container, no meu pod, eu compartilho o IP, 10.0.0.1, e eu também posso compartilhar file system.

**[08:57]** É dessa forma aqui que você vai fazer isso. Você pode fazer aqui que vai funcionar de boa. Quando você está trabalhando com sidecar, você pode fazer aqui que vai funcionar de boa. Quando você está trabalhando com um sidecar, isso pode acontecer. Você pode criar um volume para compartilhar informações de log, informações de arquivo e vai funcionar de boa. Então, é dessa forma que a gente faz a declaração do volume lá no sistema de arquivo do nosso pod. Bom, agora que você entendeu aqui, vamos do volume lá no sistema de arquivo do nosso pod. Certo? Bom, agora que você entendeu aqui, vamos para a parte prática e fazer algumas implementações de volumes aqui no Cluster Kubernetes.

---

← [Storage Class](../m11-persistencia-de-dados-e-volume/dp06-m11-a06-storage-class.md) · [Momento de prática](../m11-persistencia-de-dados-e-volume/dp06-m11-a08-momento-de-pratica.md) →
