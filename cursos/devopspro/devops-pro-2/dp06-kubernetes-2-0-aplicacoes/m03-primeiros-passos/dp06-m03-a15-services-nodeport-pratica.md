---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Primeiros passos"
aula: 15
titulo: "Services Nodeport - Prática"
duracao: "10:12"
status: transcrita
conteudo_id: 652
video_id: "bfb8b1f9-b0e3-4b21-bf64-b8501e8fe467"
temas: []
---

# Services Nodeport - Prática

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Primeiros passos](dp06-m03-primeiros-passos.md)

← [Services Nodeport - Introdução](../m03-primeiros-passos/dp06-m03-a14-services-nodeport-introducao.md) · [Service loadbalance external name](../m03-primeiros-passos/dp06-m03-a16-service-loadbalance-external-name.md) →

## Transcrição

**[00:00]** Vamos lá, vamos criar aqui então agora o nosso service do tipo NodePort. Para fazer isso é muito fácil, eu vou pegar aqui e vou mudar para NodePort, certo? E agora, se eu vir aqui e atualizar aqui o meu service, eu vou deixar aqui ainda esse carinha rodando, certo? E eu vou fazer o seguinte, eu vou entrar aqui em aula, beleza? Tá aqui, vou executar o kubectl apply menos f deployment. E aí, beleza, ó, ele vai alterar aqui a configuração do meu service, e se eu executar aqui agora, kubectl get service, ou get svc, aqui, ó, mudou aqui a informação do meu serviço só antes eu tinha ele como cluster IP utilizando aqui o IP interno eu tinha aqui o externo como nome beleza isso vai acontecer mesmo e agora olha como é que mudou aqui a porta não é mais só 80 ele está utilizando a 32.400.

**[01:06]** Isso significa o que? Essa porta aqui é a porta que ele está utilizando nas máquinas que fazem parte do Cluster Kubernetes para poder acessar aqui a aplicação. Legal, mas a gente aqui está utilizando o nosso Cluster Kubernetes utilizando o Docker, utilizando o K3D. Como é que eu faço para acessar esse cara, para poder acessar aqui a nossa aplicação? Se você estiver utilizando um ambiente Linux, se você estiver rodando toda a sua solução do K3D, do Docker, toda a instalação Linux como eu tô fazendo aqui dá para fazer você pode utilizar aqui ó o docker container ls pegar aqui o IP de alguma dessas máquinas aqui de qualquer uma dessas máquinas ou melhor desses containers que estão sendo aqui as máquinas do cluster kubernetes deixa eu pegar aqui por exemplo esse carinha aqui que é o agent esse aqui é o server 2 mas não tem problema vou pegar esse id aqui docker container inspect coloco aqui eu vou pegar o ip que vai ser 172 18.0.4 deixa eu até pegar aqui botar no notepad certo aqui aqui o ip beleza e a porta se não me engano é a 32 e 400 né aqui 32 e 400 mas vamos dar uma olhada vamos confirmar com o bctr get service é isso mesmo a memória

**[02:49]** ainda tá boa então eu vou ver aqui e vou abrir certo aqui ó dessa forma 32 e 400 rolar vamos ver vamos ver a de ó aqui já não foi aí não está funcionando porque isso porque eu estou utilizando com tênis na então ele realmente não vai funcionar se você tiver um ambiente 100% Linux, funcionaria. Porque aqui, por conta do WSI, não está funcionando. Mas vamos fazer um teste aqui. CURL http:// E eu vou colocar aqui o IP junto com a porta.

**[03:38]** 32 e 400. Aqui, dessa forma, internamente, direto aqui no cluster Ou melhor, direto aqui no meu Linux, ele funcionou Então aqui, ó, você vê que ele não funciona, por quê? Por conta do WSL, por conta da parte de virtualização que o WSL faz no meu ambiente Windows Então se você estiver utilizando o Mac, se você estiver utilizando o WSL, ele meu ambiente Windows então se você tiver utilizando Mac se você tiver utilizando o WSL e não vai funcionar a não ser que você faça dessa forma aqui mas é importante você ver aqui e cara não funciona eu não vou nem cortar que a parte que não funcionou para você ver que realmente não vai rolar como é que eu faço para resolver nesse caso aqui? Onde eu estou rodando local com um K3D, mas eu quero acessar o meu service do tipo NodePort.

**[04:31]** Sem ter que pegar o IP ou ter que fazer nenhuma gambiarra no meu ambiente. Eu posso fazer o seguinte lembra que eu tenho um recurso de port bind no K3D onde eu vinculo uma porta da minha máquina com a porta do container no K3D também na criação do meu cluster Kubernetes com K3D então eu vou utilizar esse recurso eu venho aqui primeiro no meu deploy vou alterar aqui para adicionar melhor, para definir aqui a minha porta que vai ser utilizada pelo meu serviço de modo fixo não vou botar aqui fixo o 30 mil e aí eu aplico esse cara de novo o clube ctr a pai menos f deployment ele vai alterar aqui o kubectl get-service agora ele tá com um fixo a 30 mil e eu vou fazer agora o seguinte eu vou recriar o meu cluster kubernetes fazendo bind de porta da mesma forma que eu fiz antes lá na nos primeiros passos do K3D eu venho aqui K3D cluster limite meu cluster removo esse cara não vou deletar ele aqui e a gente vai trabalhar aqui com o port bind da mesma forma vem aqui ó cá 3D cluster deixa eu limpar aqui e cá 3D o cluster cliente meu cluster e aqui eu vou colocar

**[06:13]** os férias como três agent como três também e aqui eu faço o porte mais colocando aqui a porta 8080 vou trabalhar com ela vou fazer melhor trabalhar com a porta 30 mil e aí eu coloco aqui a 30 mil também e aqui eu defino na como a porta do de balança beleza executo ele vai fazer todo o processo de criação de novo do meu cluster e só que agora fazendo o porte mais também na que a gente já tinha feito na aula sobre o K3D, deixa só ele terminar aqui o processo e a gente continua. Aqui foi, se eu executar aqui agora kubectl get nodes, tá lá mesma coisa, docker container ls, agora eu tenho aqui o port bind aqui ó também da porta 30 mil e se eu executar aqui ó não crie cubctl apply menos f deployment a lá e criou de novo mil certo tá aqui utilizando e então agora se eu vir aqui na e botar local host na porque agora eu tô utilizando o porte mais e botar aqui a 30 mil a la funciona eu consigo acessar e ele faz o balanceamento de carga a lá e faz o balanceamento entre as minhas réplicas caso eu queira trabalhar internamente também com uma aplicação interna dentro do meu cluster acessando a aplicação eu

**[07:56]** não vou utilizar a porta 30 mil a 30 mil ela só é utilizada para acessar externamente se eu quiser utilizar internamente eu vou utilizar a porta declarada no serviço e que é a 80 só para gente confirmar isso vamos executar aqui ó cubi CTL run vou botar aqui o prompt de novo eu vou fazer o seguinte eu vou botar aqui essa flag rm porque quando eu coloco essa flag aqui no momento em que eu paro de utilizar esse pod eu encerro aqui a utilização desse pod ele já faz a exclusão dentro do kubernetes eu vou fazer isso aqui menos it vou botar aqui a imagem na image ubuntu e eu vou utilizar o //bin//bash executo ele vai fazer a criação de novo do pod só que agora com o terminal aqui ativo beleza eu venho aqui agora kubectl ou melhor kubectl apt update para a gente instalar aqui o call apt install call passando aqui o yes, executo e ele vai fazer aqui o processo para mim de instalação de novo do call, beleza, já é rapidinho aqui, se eu vir aqui agora agora com e colocar o nome do meu serviço que é web color se eu colocar aqui a porta é 30 mil vai dar ruim ela ele não consegue conectar porque porque a porta 30 mil é a porta das máquinas

**[09:41]** que fazem parte do curso da k é para acessar externamente é para acessar aqui ó de fora se eu quiser acessar internamente eu tenho que utilizar a porta do service que no caso é 80 a lá aí ele vai lá e cria pra mim e processa então toda vez que eu criei um service do tipo NodePort, ele também vai se comportar como cluster IP. Então, isso você tem que estar em mente.

---

← [Services Nodeport - Introdução](../m03-primeiros-passos/dp06-m03-a14-services-nodeport-introducao.md) · [Service loadbalance external name](../m03-primeiros-passos/dp06-m03-a16-service-loadbalance-external-name.md) →
