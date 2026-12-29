---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Métricas e monitoramento com Prometheus"
modulo: "AlertManager"
aula: 4
titulo: "AlertManager no Kubernetes"
duracao: "15:03"
status: transcrita
conteudo_id: 220
video_id: "64043640-20e1-4b28-b116-ee6a0b4463cc"
temas: []
---

# AlertManager no Kubernetes

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Métricas e monitoramento com Prometheus](../dp09-metricas-e-monitoramento-com-prometheus.md) › [AlertManager](dp09-m04-alertmanager.md)

← [Alert Manager](../m04-alertmanager/dp09-m04-a03-alert-manager.md)

## Transcrição

**[00:00]** Bom, para a gente começar a nossa setup aqui, eu tenho aquela aplicação que eu estou utilizando, que é a cadastro de produto, com o Prometheus aqui habilitando as métricas, habilitando as métricas Prometheus via Notations. E aqui eu tenho as configurações de alerta e o alert rules do Prometheus que eu utilizei no exemplo do doc. Então vou utilizar os mesmos exemplos que eu utilizei no doc só que agora fazendo setup com o Prometheus no Kubernetes. Para fazer o setup do Prometheus no Kubernetes eu vou utilizar o Helm então basicamente eu vou alterar os velos de configuração do Helm e vou aplicar configurando aí os alert rules e o alert manager eu já tenho aqui um cluster kubernetes CTL get nodes é um cluster kubernetes rodando no K3D mas pode utilizar qualquer kubernetes que você tiver utilizando aí não tem problema nenhum então a primeira coisa é fazer a instalação aqui fazer o deploy da minha aplicação vou aplicar aqui pastaapp-r pra ele fazer recursivo aplicou, ctrl, getall ele vai fazer aqui o deployoimento nenhum tá aqui criando eu vou fazer o seguinte eu vou dar outro gato show e vou esperar ele terminar aqui de criar o depoimento fazer o download da imagem e criar os meus pode testar esse cara e aí fazer a instalação do Prometeus. Vamos só esperar ele terminar aqui a instalação.

**[01:45]** Agora sim tá rodando eu vou fazer um port forward aqui o meu service porque como eu tô com ele aqui load balancer mas como ele tá rodando local não vai gerar IP eu vou fazer com port forward. port.ubctl port.foldsvc api-service port 8080 80 vou aplicar aqui beleza já fez aqui vou só dar uma olhada no meu browser, deixa eu só abrir aqui no browser, localhost 8080 swag, a lá, a aplicação está rodando, está aqui listando, numa boa, então beleza, já está funcionando uma boa beleza já tá funcionando deixa eu ver só se as métricas estão aqui também a roupa o netflix a minhas métricas também então já posso partir para instalação do prometeu para instalar o prometeu eu vou utilizar lá o artef artifact hub igual fiz na outra instalação.

**[03:07]** Vem aqui Prometheus. Opa. Prometheus. Vou usar aqui o community. E vou seguir aqui passo a passo novamente. Vou adicionar aqui o repositório. Só para a gente conferir aqui. Helm. Rapplist. não tem nada vou adicionar aqui prometeus community vou adicionar aqui também esse segundo beleza realme repo update beleza limpo aqui pubcetel não, realme apple wish tá lá já tem agora os dois rodando agora eu vou pegar o o values que é utilizado como template para instalar o meu Prometheus help me show values Prometheus, deixa eu só copiar aqui Prometheus community barra Prometheus prometeu ele vai soltar aqui pra mim o values eu vou agora botar aqui em um arquivo yaml e beleza, criou o arquivo pra mim beleza, então eu tenho aqui o template que eu vou utilizar nesse caso aqui, eu vou habilitar todos os serviços vou deixar ele utilizar o post-it volume sem problema

**[04:47]** nenhum eu vou focar aqui só na configuração do alert rules e do alert manager que no caso tá 1263 vou vir aqui 1263 aqui ó em server files que é justamente toda a parte de configuração do prometheus e aqui em cima se eu subir mais um pouquinho aqui ó o alert manager files então tem aqui do prometheus e aqui do alert manager vou mudar aqui primeiro do aqui ó no alert rules.com.br vou pegar justamente aqui o conteúdo do alert rules que eu utilizei lá no doc a mesma coisa não vou mudar nada você vê que a configuração é a mesma vou colar aqui ó em caso lógico vou só inventar para ele tá aqui no formato certinho vou tirar esse essas chaves aqui porque eu tô definindo o valor beleza já defini aqui o meu alert rules e agora eu vou pegar aqui as configurações do alert manager vou fazer a mesmíssima coisa vou no caso aqui fazer separado deixa eu subir aqui no caso global não tem nada vou deixar aqui a mesma coisa sem nada vou pegar aqui o alert manager vou pegar as rotas no caso aqui em route vou trocar aqui no caso eu tenho que indentar esse cara

**[06:29]** tá aqui na indentação certa aqui tá certo também e agora eu vou pegar os receivers aqui também beleza aqui também fazer a identificação marota aqui no global não colocar nada então tá tudo certo beleza agora eu posso fazer a instalação baseado nesse velas uma coisa que eu vou fazer aqui diferente é o seguinte eu vou criar um namespace ctrl create namespace monitoramento vou criar aqui o namespace e vou instalar o prometheus fazer a mesma coisa que eu fiz antes realmente tal prometeu prometeu com mil nítida barra prometeu é que eu só vou passar o nome space igual a monitoramento e vai instalar nesse namespace de monitoramento tem que passar também aqui o values ele vai fazer o setup correto fez a instalação ok eu venho aqui, pubctl get all menos n monitoramento tá lá rodando aqui tá criando aqui para mim ó no caso ele pegou tudo

**[08:14]** botou o NodeExporter para coletar os dados do nó do meu cluster o kubestate matrix, o push gateway, o server e o alert manager. Se eu quisesse não precisava colocar o push gateway, mas vou deixar ele aqui rodando sem problema e eu tenho aqui também os services. Aqui no caso estão todos como cluster IP. Eu vou utilizar o port forward para acessar todos eles, vai ficar mais fácil deixa eu até já criar aqui, deixa eu ver se já instalou tudo, já tá aqui com tudo rodando, fazer aqui o port forward para cada um deles vou botar aqui ctrl port svc barra 81 aqui apontando para 80 que no caso 8080 vai ser da minha aplicação menos n monitoramento beleza já está aqui rodando 90 e 90 vai ser da minha aplicação e no isen monitoramento beleza já está aqui rodando na 90 e 90 agora qual vai ser o Arrest Manager, ele também está na 80 vou pegar aqui, vou criar um outro cursor PubCTL Port Forward SVC pubctl port forward svc barra prometheus alert 82 82 80-n monitoramento

**[09:58]** tá lá, tá aqui rodando então aqui o meu alimento vou colocar aqui também o ctr forte o word svc api traço serve 8080 beleza então agora eu tenho aqui os três a minha API vamos verificar aqui agora local host 81 81 tem meu prometeu vamos só dar uma olhada lá nos targets aqui tá pegando os targets todos aqui ó o pod tá pegando as métricas certinho beleza métricas certinho beleza se eu quiser aqui agora dá uma olhada no meu alice também local rússia 82 82 falar também não dá uma olhada aqui no status dele aqui com meus alertas uma olhada no nos as URLs do Plu aqui, também tão vazias, certo?

**[11:14]** Beleza, aqui rodando de boa, ok, agora eu vou fazer o teste justamente fazendo também a mesma coisa que eu fiz antes criar aqui um um best aqui vou executar um loop para ele ficar ali fazendo a busca pra mim só pegar o url e vou rodar aqui while true do pro vou colar aqui no caso aqui vai ser produto sleep1 done está executando beleza vamos dar uma olhada aqui agora nos meus alertas tá de boa consigo ver aqui ó vou dar aqui tá de boa eu posso adicionar aqui o painel também deixa eu pegar lá no meu VSCode que fica mais fácil de pegar aqui a load vamos ver aqui executar, está de boa também está ainda aumentando deixar só estabilizar e beleza não tá com problema nenhum deixa eu duplicar aqui ó tô com os meus alertas de boa tá tudo tranquilo deixa só estabilizar aqui e ainda tá aumentando

**[13:06]** ainda tá aumentando eu vou fazer o seguinte eu já vou colocar aqui meio segundo ele já disparar o alerta a gente espera ele vir aqui disparar. Ah lá o Mongo já entrou em pendingGEN porque já está com valor já passou aqui o 0.15 já tá aqui também entrou aqui ó no no pende aqui no caso em cinco segundos que a porque vai entrar em faim também a lá no caso já até disparou e até e também vai entrar em seguida se eu for um alert manager, deixa eu subir aqui, já disparou o MongoDB, se eu for aqui na URI do MongoDB, já está a minha notificação disparada.

**[14:16]** Vamos ver o da API agora. A API ainda está. Ainda está em pending. Vamos dar uma olhada aqui, esperar ele entrar em filing olha lá, disparou o alerta, aqui 0.384 e vai lá mais números e aqui o value 1.8 eu vi aqui os dois alertas e no mongo já tem o alerta aqui e na API também é assim que eu configuro o alert manager no kubernetes

---

← [Alert Manager](../m04-alertmanager/dp09-m04-a03-alert-manager.md)
