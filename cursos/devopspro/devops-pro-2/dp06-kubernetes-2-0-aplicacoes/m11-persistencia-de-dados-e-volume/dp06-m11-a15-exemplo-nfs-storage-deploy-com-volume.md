---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Persistência de Dados e Volume"
aula: 15
titulo: "Exemplo - NFS Storage - Deploy com Volume"
duracao: "06:15"
status: transcrita
conteudo_id: 770
video_id: "61c357f1-b704-4641-921f-0c3482d21de6"
temas: []
---

# Exemplo - NFS Storage - Deploy com Volume

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Persistência de Dados e Volume](dp06-m11-persistencia-de-dados-e-volume.md)

← [Exemplo - Provisionamento Dinâmico - Introdução](../m11-persistencia-de-dados-e-volume/dp06-m11-a14-exemplo-provisionamento-dinamico-introducao.md) · [Limit range para volume](../m11-persistencia-de-dados-e-volume/dp06-m11-a16-limit-range-para-volume.md) →

## Transcrição

**[00:00]** Então vamos lá, eu tenho aqui o meu cluster Kubernetes, né? Kubectl get nodes, meu cluster Kubernetes criado lá na DigitalOcean. Eu tenho aqui o meu cluster Kubernetes já criado, eu não tenho mais o NFS, eu deletei ele daqui. Se eu entrar aqui no meu projeto, já não tenho mais ele aqui. Só vou ter então os meus storages da DigitalOcean que são disponibilizados, se eu vir aqui, Kubectl get pv, eu não tenho aqui mais nenhum Kubectl get pvc, também não tenho mais nada agora se eu vir aqui como eu mostrei no outro vídeo, kubectl get storage class, eu tenho aqui os storage class que eu posso utilizar. No caso, eu vou utilizar aqui esse primeiro, que é o default, o do block storage, certo?

**[00:56]** Então, eu vou vir aqui e vou alterar aqui o meu manifesto. A primeira coisa que eu vou fazer é tirar esse pv, porque esse PV, o persistente volume claim, que está apontando aqui para o NFS, eu criei para apontar para um volume estático, para um volume que eu criei manualmente. Aqui no caso, eu não vou precisar. Então, eu vou matar esse cara, esse PV, e o que eu vou fazer aqui é alterar o meu persistent volume claim. E aqui no meu manifesto eu não vou mudar nada. Por quê? Porque eu estou trabalhando aqui com o persistent volume claim, com a solicitação de uso de um storage. Então basicamente a alteração que eu vou ter que fazer aqui é só o Storage Class Name.

**[01:46]** Porque eu vou precisar de um Storage de Read Write 11 e que tenha 4 GB. Eu só vou mudar o Class Name, que eu vou trabalhar agora com outro Storage Class. Então, eu vou pegar aqui o nome do Storage Class. Vou colocar aqui e simplesmente vou aplicar sabe isso é tão simples quanto isso cara, tão simples quanto isso percebe como é que você vai evoluindo nos conceitos e na implementação e a mudança vai ficando muito mais simples, você implementar em diversos cenários vai ficando mais simples é simplesmente mudar aqui o storage class name aqui eu não preciso mudar porque eu já tô apontando por persistent volume claim correto que é o que eu tô utilizando eu vou vir aqui kubectl apply aplicou aqui ó criou beleza clubectl agora get pv vamos ver a lá ó ele criou um volume para mim ele já criou aqui dinâmica dinamicamente para mim um pv e ele vai estar linkado ao meu pvc olhar aqui tá lá ó já linkado ao pvc se eu vir aqui na digital ocean cadê?

**[03:06]** aqui em block storage ele vai ter um storage aqui criado ele acabou de criar um storage para mim e agora se eu vir aqui eu preciso ver aqui o meu service get service aí está em pending aqui ainda mas se eu vir aqui com o bctl getPod, está aqui já rodando, vamos só esperar ele pegar aqui o IP, o IP do service, vou botar aqui um lote para a gente ir verificando, bctl get service vamos ver aqui deixa ele aparecer aqui leva um tempo aqui ó ele provisionou para mim aqui um ip e se eu pegar esse ip aqui agora e colocar lá no debiver deixa eu mudar aqui vou editar a conexão certo vou? Vou colocar aqui, dou um ok, ele vai falar que foi modificado, beleza, não quero salvar as alterações do script, mas eu quero carregar aqui o banco de dados. Como eu não mudei senha, não mudei nada disso, é só mudar o endereço, beleza, aqui são os dados que eu estava carregando antes, deixa eu salvar deixa o script aqui que a gente vai usar mas aqui esquema, public, tabela está vazio, eu vou acabar aqui criando de novo beleza?

**[04:38]** vou aqui criar de novo e agora eu vou ter aqui a minha tabela, se eu atualizar aqui vou ter aqui a minha tabela. Se eu atualizar aqui. Está aqui a minha tabela. Beleza. Com as informações. Se eu visualizar aqui os dados. Eu consigo ver os dados. Aqui da minha tabela. E agora eu vou fazer aqui a mesma coisa. Se eu pegar aqui. Cube CTL. Opa. Cube CTL. Get. Pode. aqui a mesma coisa se eu pegar aqui o clube ctr o clube ctr get pode e dele tá aqui o meu pode clube ctr de it pode aqui de novo e agora criar aqui o meu pode a live vai criar novamente se eu tentar conectar ele vai continuar com as informações, por quê?

**[05:26]** Porque eu tenho aqui, né, o meu volume mapeado e ele vai conseguir restaurar as informações sem problema nenhum. Deixa eu vir aqui, olha lá de novo, tabela, beleza, ver os dados, estão lá os meus dados de novo. Deixa eu apagar aqui para aparecer melhor, né, ver aqui os dados estão lá os meus dados de novo deixa eu apagar aqui para aparecer melhor na ver aqui os dados cadê beleza apareceram os dados então essas são as formas que eu quero mostrar para você para você utilizar a persistência dos dados utilizando o volume a gente viu como utilizar com o host path com NFS e com o serviço de cloud. É claro, tem outras formas de você trabalhar, mas aqui você já conseguiu visualizar as possibilidades e como você pode implementar.

---

← [Exemplo - Provisionamento Dinâmico - Introdução](../m11-persistencia-de-dados-e-volume/dp06-m11-a14-exemplo-provisionamento-dinamico-introducao.md) · [Limit range para volume](../m11-persistencia-de-dados-e-volume/dp06-m11-a16-limit-range-para-volume.md) →
