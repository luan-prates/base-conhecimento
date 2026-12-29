---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Outras Formas de Deploy"
aula: 10
titulo: "StatefulSet - Prática"
duracao: "21:18"
status: transcrita
conteudo_id: 819
video_id: "b4f4b47f-7311-4533-8f8e-63725fc7bad2"
temas: []
---

# StatefulSet - Prática

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Outras Formas de Deploy](dp06-m14-outras-formas-de-deploy.md)

← [StatefullSet - Introdução](../m14-outras-formas-de-deploy/dp06-m14-a09-statefullset-introducao.md) · [StatefulSet - Retenção do Volume](../m14-outras-formas-de-deploy/dp06-m14-a11-statefulset-retencao-do-volume.md) →

## Conteúdo

Manifesto Inicial do NGINX

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: nginx
spec:
  selector:
    matchLabels:
      app: nginx-state
  replicas: 1
  template:
    metadata:
      labels:
        app: nginx-state
    spec:
      containers:
      - name: nginx
        image: nginx
        ports:
        - containerPort: 80
          name: web
---
apiVersion: v1
kind: Service
metadata:
  name: nginx
spec:
  selector:
    app: nginx-state
  clusterIP: None
  ports:
  - port: 80
    targetPort: 80
```

## Transcrição

**[00:00]** Bom, então vamos lá. Vamos começar aqui a entender melhor o Stateful Set partindo aqui de um deploy clássico utilizando o Nginx, certo? Eu vou colocar esse arquivo de manifesto aí embaixo na plataforma, mas é um manifesto basicão. É um Nginx aqui basicão. E o que acontece com esse cara? Aqui eu estou trabalhando com uma aplicação e statement ele não persiste aqui estado nenhum e tô utilizando o certo aqui no caso eu já tenho rodando aqui ó clube CTL get all já tô com ele aqui rodando para mim ó tá aqui ó só tá com um cluster IP deixa eu até mudar aqui para gente ver a um, um ponto muito importante, esse cluster Kubernetes aqui, ele tá rodando na DigitalOcean, mas você pode utilizar aí no seu ambiente local também sem problema.

**[00:54]** Eu vou utilizar aqui a DigitalOcean porque eu quero mostrar pra você também a escala dos volumes, dos stories, então aqui vai ficar mais fácil de te mostrar do que no ambiente local mas você pode fazer sem problema nenhum então vou salvar aqui deixa eu abrir aqui KubCTL apply menos F e aqui o enginex nossa voz até falhou aqui mas beleza que alterei KubCTl get all ele vai daqui a pouquinho criar aqui para mim o ip mas basicamente eu tenho aqui um ambiente padrão na onde eu vou rodar aqui um service 808080 beleza e aí eu vou abrir aqui o meu browser e vou colocar localhost 8080 beleza lá tô rodando o nginx caso eu queira escalar essa minha aplicação eu posso pegar aqui na colocar aqui o número de réplicas certo botar aqui no caso vou botar 20 aqui talvez ele não consiga criar todos mas vamos em next e aí eu coloco aqui é o watch cube ctr get pode e aí a gente vai ver aqui aumentando o número de répteis na aqui da minha aplicação

**[02:35]** cadê deixa eu ver aqui o que aconteceu aqui a putz olha só faz certo que dá certo né acabei colocando aqui duas vezes não tem problema não aparelho aqui de novo beleza ele vai começar aqui a fazer a escala da aplicação de uma forma aleatória e vai colocar aqui em diversos lugares né então essa é a característica do deployment. Vamos agora migrar esse cara aqui para utilizar o StatefulSet. E aí o que vai acontecer aqui? Ele vai ter uma escala muito mais controlada e cada um desses pods aqui que ele for criar vai ter o seu próprio volume. Aqui eu não tenho volume ainda, poderia ter um volume compartilhado, utilizando o conceito do persistent volume, persistent volume claim mas aqui agora a gente vai trabalhar com o stateful set e aí, pra trabalhar com o stateful set primeiro, eu vou deletar aqui tudo, tá?

**[03:37]** vou executar aqui o kubectl delete-f enginex, certo? matei aqui esse cara. E agora eu vou fazer o seguinte. Eu vou colocar aqui uma réplica. E aqui no kind, ele vai alterar. De deployment, eu vou colocar aqui o state full set. Olha lá, ele já até tem um autocomplete, mas ele botou aqui já tudo. No caso eu vou cancelar, botar aqui só o statefulset, certo? E agora, o que vai acontecer aqui? Eu preciso definir toda a especificação do statefulset, que é muito parecida aqui com o do deployment, mas tem algumas alterações. A primeira é que eu tenho que colocar aqui o service name.

**[04:28]** No caso aqui, eu vou utilizar nginx. O que é o service name? Vai ser o nome que esse pod vai ter, ou melhor, os pods vão ter para serem acessados via rede. A gente vai ver isso daqui a pouquinho. Mas a gente vai botar aqui o o serviço como o cfn como engenhex e aqui eu vou junto com isso eu vou fazer o seguinte eu vou adicionar aqui também na junto no meu template aqui eu preciso adicionar o volume claim template. Aqui, volume claim template. O que é esse volume claim template? É justamente a definição do persistent volume claim que eu vou utilizar para solicitar todos os volumes das minhas réplicas.

**[05:30]** ou seja quando eu crio um pod utilizando o deployment e eu preciso escalar eu só defino uma vez o persistente volume claim porque eu vou utilizar apenas um persistente volume como aqui eu vou criar volumes dinamicamente porque eu ainda não sei a quantidade de réplicas que o stateful set vai criar aqui para mim eu preciso criar um template por persistente volume claim. Eu preciso criar aqui qual vai ser a base para solicitar os meus persistente volumes, para criar vários persistente volume claims e criar vários persistente volumes. Se você ainda não está habituado, se você ainda não conhece bem os conceitos de persistente volume e persistente volume claim, volta lá no nosso capítulo de persistência de dados, de volume, e depois você volta para cá. Porque é importante você ter esses conceitos bem definidos.

**[06:17]** Então, defini aqui o volume claim template para criar os meus persistente volume client para cada réplica aqui do statefulset então vou definir aqui e aqui eu vou colocar é meta data vou colocar aqui é o nome botar aqui é o name deixa eu botar ele mais para cá e aí eu vou botar www, certo? Ele já está até aqui fazendo o autocomplete para mim. E aí eu vou colocar aqui o spec. O access mode, ele vai ser read, write, on-se, certo? Eu vou utilizar aqui o resource request. Poderia colocar aqui qualquer valor de storage. Como a gente vai trabalhar com um arquivo pequeno, eu vou colocar aqui, sei lá história de como a gente vai trabalhar com um arquivo pequeno eu vou colocar aqui sei lá vai é um giga mesmo certo dessa forma e agora o que que eu vou ter que fazer aqui junto com a especificação aqui do presidente volume claim da concluem template eu preciso também colocar aqui o meu storage class ele tá até mostrando o storage class name storage class name e aí como é que eu vou saber qual o storage class name que eu vou utilizar você precisa utilizar o que tá disponível aí no seu cluster kubernetes se você tiver local você vai utilizar o seu ambiente local se você tiver utilizando ambiente de nuvem você vai utilizar do ambiente de nuvem e aí como é que você faz para saber isso você vai ver aqui e vai executar o ctrl get e storage opa storage class e aí você vai ter aqui todos os storage classes. No caso aqui eu vou utilizar o DOBROCKSTORAGE,

**[08:07]** certo? Que vai ser read write on. Pô Fabrício, mas eu não tenho que colocar read write many porque eu vou ter vários pods? Não, você não precisa. Por quê? Porque cada pod vai ter o seu próprio volume, vai ter o seu persistent volume claim e vai ter o seu persistent volume. Então, você não precisa se preocupar com isso. Beleza, defini aqui o meu volume claim template. O que eu vou fazer aqui agora? Eu vou criar o mapeamento aqui do volume no meu pod. E aí, eu não preciso declarar aqui o volume dentro do meu pod. Por quê? Porque eu já declarei aqui o template. Ele já vai ser criado. Então, eu vou vir aqui no meu container e vou declarar aqui o volume mount.

**[08:59]** Certo? E aí, eu vou definir aqui o mount path. Igualzinho eu fiz com o volume lá atrás no caso é o sr barra share barra nginx barra html aí já até colocou aqui pra mim certo no caso aqui eu não vou botar propagation não vou botar aqui também sub path certo e aqui o name vai ser www certo e aí o próprio statefulset ele vai fazer esse gerenciamento aqui pra mim do persistent volume claim criado e aqui do volume mount mapeado legal beleza só que se eu trabalhar dessa forma aqui com o statefulset dessa forma o meu arquivo o index.html ele não vai existir porque eu não tô criando ele aqui em momento nenhum então eu vou fazer o seguinte eu vou fazer a mesma coisa que eu fiz lá atrás com o volume e utilizando o init container eu vou fazer um compartilhamento desse volume aqui criado com o init container para ele criar o arquivo index.html se você não sabe esse conceito do init container volta para o capítulo de ciclo de vida do pod para você entender melhor mas basicamente eu vou criar aqui um init container certo onde eu vou colocar o nome aqui de volume page certo bem parecido com que a gente fez no capítulo de init container do ciclo de vida do pod vou utilizar aqui uma imagem aqui no caso vai ser a busy box certo

**[10:48]** opa busy box opa sim a imagem do busy box e eu vou fazer o seguinte eu vou executar aqui um comando que vai ser justamente o para criar essa minha essa minha página que no caso eu vou simplesmente executar aqui um comando shell passando aqui como parâmetro o menos ser e eu vou pegar o nome do pod, aqui hostname, certo? E vou colocar esse nome, esse conteúdo aqui, que vai ser o nome do meu host, eu vou colocar em barra app barra index.html, certo?

**[11:44]** Dessa forma aqui. E aí, o que vai acontecer aqui? Eu vou conseguir pegar o nome do meu pod e colocar no arquivo index.html. E aí, o que vai acontecer? Cada pod vai ter um arquivo HTML diferente, porque ele vai escalar de forma individual os volumes vai ser persistido um volume para cada vai ser mapeado um volume para cada pode e aí dessa forma eu consigo ter várias réplicas com vários arquivos é diferente porque cada um vai ser o nome diferente e vai ter o seu próprio arquivo index.html com esse nome mapeado. Então beleza, agora o que eu vou fazer aqui? Eu vou botar o volume mount mapeando aqui o diretório barra app utilizando o nome www também e aqui no caso eu vou tirar esse cara dessa forma aqui ó volume mount o mount path e aqui eu vou tirar esse cara dessa forma aqui ó volume mount o mount path e aqui eu vou utilizar o mesmo volume que é o www que tá especificado aqui no volume claim template certo bom legal então feito isso vamos agora executar esse cara e ver o que que vai acontecer eu vou colocar aqui uma réplica apenas e eu vou executar aqui com o bctr a antes de executar vamos fazer o seguinte vamos ver aqui na dista ocean e vamos procurar aqui ó em volumes block storage a gente vai ver que não tem nenhum eu não tenho nenhum volume aqui ó beleza não tenho né Tá certo então agora a gente vai fazer o seguinte eu vou executar cubctl apply

**[13:27]** menos fng next beleza e vai criar aqui para mim cubctl get pod aqui ó ele tá executando aqui o init para mim e aqui ó repara olha só como é que já mudou aqui a estrutura do meu pod O meu pod agora Ele não tem aquela mesma estrutura de nomes Que tinha antes com o deployment Por quê? Porque aqui eu criei uma réplica só Trabalhando com o stateful set Então é uma escala controlada Então eu consigo ter justamente também aqui Uma previsibilidade do host do nome na de cada um dos meus podes aqui ó em de next traço zero porque porque é o primeiro né aqui no caso eu tô trabalhando com a rei então começa com zero e vai ser o nome do meu statefulset, traço aqui o index, começando com 0, igualzinho com array.

**[14:27]** Se eu vir aqui, cubctl get replica7, aqui ele não cria um replica7 para mim. O statefulset não cria replica7. Por quê? Porque ele faz a escala de forma controlada. Certo? Então, vamos lá. Kubectl get pod. Está aqui, ó, rodando. Beleza. Se eu vir aqui, Kubectl get service osvc, ele ainda está criando aqui para mim, IP. É estranho. Ah, não. É porque eu tinha deletado, né? Tem 83 segundos. Daqui a pouco ele vai criar. Beleza, não tem problema. Então daqui a pouquinho a gente volta nele, mas aqui eu botei uma réplica. E vamos dar uma olhada aqui no meu volume.

**[15:14]** Se eu atualizar aqui, quantos volumes eu tenho. Olha lá, tenho um volume mapeado ali para ser utilizado no meu NGINX. Daqui a pouco ele vai me dar aqui o IP, demora um pouco aqui mas não tem problema vamos fazer o seguinte né aquele mesmo esquema kubectl port forward svc SVC No caso eu acho que o nome é Nginx Deixa eu botar aqui Barra Nginx 8080 80 Vamos ver se é Nginx mesmo Se eu vir aqui agora e atualizar Olha lá, Nginx Zero Pegou o nome do meu pod e colocou no arquivo Index.html Agora vamos ver o que vai acontecer comigo escalando esse cara.

**[16:10]** Eu vou pegar aqui e vou limpar e criar aqui, no caso, vamos começar pequeno. Vamos começar aqui com 3. Eu vou criar mais duas réplicas. Vamos fazer o seguinte. três eu vou criar mais duas réplicas vou fazer o seguinte eu vou executar aqui kubectl apply menos f end next e eu vou executar aqui o comando watch com o kubectl get pod executo vamos ver o que vai rolar a lá ó ele começou a criar aqui mais uma réplica mas eu pedi três réplicas e só criou mais uma porque cara a escala com o stateful set é controlada então a lá ó ele cria mais uma réplica para depois criar a próxima e cada um vai ter o seu próprio volume se eu pegar aqui agora e atualizar que que vai acontecer aí eu tirei aqui né o port ford mas aqui ó ele escalou se eu vir aqui no meu volume eu vou ter mais dois volumes no total de três volumes aqui ó mais dois foram criados e eu vou colocar aqui agora deixa eu ver se ele já criou aqui para mim não vou colocar aqui para o CTL get service a pegar o endereço lá que ó beleza e aí se eu colocar aqui que que vai acontecer eu vou conseguir acessar o meu pod aqui, ó, Nginx 0, e se eu der refresh aqui, né, ele vai intercalando entre as minhas réplicas.

**[17:50]** Aqui ele não tá fazendo, mas conforme eu ficar fazendo aqui constantemente, ele vai fazer essa mudança. Deixa eu abrir aqui num outro navegador, botar aqui, por exemplo. Aqui, já está aqui com o 1. E por aí vai. Então, aqui o comportamento do service está igualzinho. E se eu vir aqui agora e aumentar o número de réplicas para, sei lá, para 10, vai acontecer exatamente a mesma coisa. Eu vou vir aqui, vou dar um Apply, e ele vai fazer aqui a escala sequencialmente. Ele vai para o 3, depois ele vai para o 4, 5, até chegar no 9, que é o total.

**[18:38]** Vai ser de 0 a 9, certo? E caso eu diminua a escala, caso eu diminua o número de réplicas, ele vai fazer aqui o mesmo comportamento. Ele vai diminuir gradativamente, sequencialmente. Não é aquela forma aleatória que o deployment e o réplica sete fazem. Deixa eu terminar aqui. Eu até botei demais, meio exager né? Botando 10, mas não tem problema. Ele vai pegar aqui, ó, o 7, né? 7, 8, e aí depois ele vai para o 9. E se eu pegar aqui o serviço, mesma coisa. Ele vai aqui, ó, alterando 3, vai para o 4, e por aí vai também da mesma forma.

**[19:23]** 9, beleza. E aí o que que acontece agora né vou botar aqui na 14 para ele fazer aqui a escala na para diminuir a escala deixa eu ver aqui ó do um apply aí vai alterar só que aí ó ele vai terminar o 8 depois vai terminar o 7 o 6 então ele vai ter aqui basicamente o mesmo comportamento mas olha só que interessante se eu vir aqui em volumes e atualizar ele vai manter aqui os 10 volumes na aquece e mantém todos os volumes ele só não atacha aqui o volume, ele vai ficar aqui retido e vai ficar aqui no meu Cloud Provider, no meu serviço, se eu vir aqui e aumentar de novo para 10 o que vai acontecer?

**[20:16]** ele vai utilizar os storages que já estão lá criados claro, até o 10, caso eu coloque 11, 12 ré réplicas ele vai criar ali novos volumes então ele vai reter isso para mim esse é o comportamento na padrão do statefulset ele tem essa escala controlada ele vai criar um volume para cada pode ele também tem na a redução de réplicas também controlada e eu tenho também a definição de nomes de forma controlada que você vê que ele sempre vai é incrementando só aqui o índice vai criando aqui novamente se eu vir aqui ó deixa eu atualizar aqui ele não criou novos volumes para mim, ele simplesmente foi lá e atachou aqui os já existentes, certo? Então esse é um comportamento básico do Statefulset, mas vamos avançar que tem mais detalhes que eu quero te mostrar.

---

← [StatefullSet - Introdução](../m14-outras-formas-de-deploy/dp06-m14-a09-statefullset-introducao.md) · [StatefulSet - Retenção do Volume](../m14-outras-formas-de-deploy/dp06-m14-a11-statefulset-retencao-do-volume.md) →
