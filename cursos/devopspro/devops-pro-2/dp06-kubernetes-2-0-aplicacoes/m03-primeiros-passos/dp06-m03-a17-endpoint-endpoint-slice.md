---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Primeiros passos"
aula: 17
titulo: "Endpoint - Endpoint Slice"
duracao: "07:23"
status: transcrita
conteudo_id: 654
video_id: "ab3e1a58-1034-42dc-9874-337a91a2d918"
temas: []
---

# Endpoint - Endpoint Slice

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Primeiros passos](dp06-m03-primeiros-passos.md)

← [Service loadbalance external name](../m03-primeiros-passos/dp06-m03-a16-service-loadbalance-external-name.md) · [Comandos importantes](../m03-primeiros-passos/dp06-m03-a18-comandos-importantes.md) →

## Transcrição

**[00:00]** Agora eu quero falar com você sobre endpoint e endpoint slice. Como é que isso vai te ajudar na hora de resolver problemas relacionados a service e vínculo aos pods? Vamos lá, toda vez que a gente cria aqui os nossos pods e vincula algum service a eles, você cria ali um ponto de conexão, você cria ali um endpoint de conexão com aquele service e como é que é esse endpoint se eu vir aqui ó o que dó quero que se eu vir aqui ó como CTL get pode eu tenho aqui 10 pode rodando e se eu vir aqui cubctl get service eu tenho meu serviço rodando e eu consigo aqui também acessar o meu service ou melhor, a minha aplicação aqui no caso na porta 30.000 está lá rodando, beleza se eu for atualizando ele vai fazendo balanceamento de carga isso porque quando eu crio o meu service e vinculo aos meus pods é criado aqui alguns outros objetos por debaixo dos panos e um deles é o endpoint então se eu vir aqui ó kubectl get endpoints aqui ó eu tenho vários endereços vinculados aqui ao meu service então toda vez que eu utilizo o selector e vinculo os ao meu serviço eu vou ter aqui endpoints criados para cada um desses podes aqui no caso eu tenho um dois três e mais sete aqui né você vê que esse endpoints ele é o endereço do pod mais a porta que você vai utilizar se eu vir aqui ó kube CTL get pods menos o wide eu vou ter aqui ó todos os IPs na

**[01:50]** que vão estar aqui sendo utilizados pelo pod vão estar vinculados aqui também cadê ó eu tenho aqui ó o 10.42.1.5 e por aí vai então uma das formas que você tem de verificar se existe o ponto de conexão entre o service e o pod é verificando aqui o isend point então por exemplo eu vou vir aqui e vou alterar aqui a nossa configuração aqui da aplicação eu vou mudar aqui o arquivo de deploy, certo? Aqui do selector aqui do meu service. E eu vou botar aqui webcolor, dessa forma aqui. E eu vou aplicar aqui a alteração. kubectl apply-f deployment.em.

**[02:39]** Olha lá, alterei. Se eu vir aqui e tentar acessar a aplicação agora, se eu der um refresh, eu não consigo. E se eu verificar aqui agora, kubectl get endpoint, eu não tenho nenhum endpoint vinculado, porque o selector não pegou nenhum pod que obedeça aquela seleção. Então, essa é uma forma de você verificar se existe a ligação entre o service e um pod ou os pods. E eu tenho também o endpoint slice. O que acontece quando você cria aqui um endpoint e você cria esse vínculo dos services? Todos esses endereços, todos esses pontos de conexão com o pod, eles precisam ser distribuídos com todos os nós do cluster Kubernetes, então quando eu venho aqui, deixa eu ver aqui quando eu venho aqui e altero aqui o selector e coloco aqui os meus pods e crio um service aqui com o kubectl apply, o que que vai acontecer por debaixo dos panos esse vínculo né do do serviço com os podes esses endereços para encontrar os meus podes eles vão ser distribuídos com todos os nós do cluster kubernetes então quando eu venho aqui e coloco o endpoints ele vai pegar todos esses endereços e mandar para cada nó. Pô legal aqui no caso eu tenho 10 endereços então fica muito tranquilo aí o tráfego dos dados é pequeno porque são poucos pontos agora imagina um cenário onde eu tenho cara 100 réplicas 200 réplicas 400 réplicas de um pod e sim

**[04:22]** isso pode acontecer isso pode ser comum acontecer principalmente quando a gente fala em ambientes de alta disponibilidade onde eu tenho ali é uma criticidade maior no meu sistema então isso pode acontecer transitar essas informações transitar todos esses endpoints ele começa a ser pesado porque aqui eu estou falando de um só mas podem ter vários, e é aí que surgiu o objeto endpoints slice, onde você pega um conjunto de endpoints e coloca em diversos arrays, por padrão o endpoints slice ele vai armazenar 100 endpoints e caso tenha alguma alteração de adição ou retirada de algum endpoint, é muito mais fácil de atualizar, porque você vai atualizar só o slice, você vai atualizar um item do array nos seus nós do cluster Kubernetes.

**[05:25]** pontos de conectividade entre o Cephs e o pod e eu tenho também o endpoint in slice que eu executo aqui ó e ele mostra aqui pra mim também a mesma informação só que no caso em arrays. Ah Fabrício mas eu só tenho um aqui, só tenho um array criado porque eu só tenho 10 pontos de conexão só tenho 10 endpoints mas se eu vir aqui ó e botar 200 aí a parada muda aí o cenário já vai ser diferente porque eu vou criar aqui é mais réplicas da minha aplicação com isso eu vou ter mais em de ponte vinculado ao meu certo e aí eu começo a ter que quebrar em e slices então se eu ver aqui agora o clubectl get pod você pode fazer esse teste aí também mas dependendo da quantidade de recursos que você tem na sua máquina ele pode não funcionar e pode não criar todos esses elementos mas vale o teste de qualquer forma você vai acompanhar aqui ó ele tá criando aqui todos os as minhas réplicas aqui da minha aplicação e se eu vir aqui agora, ele funciona, eu consigo acessar.

**[06:30]** E se eu vir aqui e executar o kubectl get endpoint, eu consigo ver aqui, tem aqui 3 e mais 200. Se eu executar aqui endpoint e slices ele já quebrou aqui em dois arrays ele já quebrou aqui em duas partes e aí o que vai ser atualizado em cada nó do cluster kubernetes vai ser essa parte e aí conforme eu vou diminuindo e aumentando ele vai atualizando também então se você está tendo algum problema de conexão do service com o pod, acesso ao seu pod via service, é importante você verificar sempre se foi criado ali o endpoint e se tem o endpoint slice.

**[07:16]** Esses dois caras são muito importantes quando a gente fala em vínculo de conexão entre o service e os meus pods.

---

← [Service loadbalance external name](../m03-primeiros-passos/dp06-m03-a16-service-loadbalance-external-name.md) · [Comandos importantes](../m03-primeiros-passos/dp06-m03-a18-comandos-importantes.md) →
