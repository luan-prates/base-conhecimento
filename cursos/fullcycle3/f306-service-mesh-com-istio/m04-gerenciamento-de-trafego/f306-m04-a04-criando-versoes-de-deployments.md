---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Service Mesh com Istio"
modulo: "Gerenciamento de tráfego"
aula: 4
titulo: "Criando versões de deployments"
duracao: "08:18"
status: transcrita
conteudo_id: 7060
video_id: "2e59561a-6f08-4ed0-a54e-1fc84561a1d6"
temas: []
---

# Criando versões de deployments

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Service Mesh com Istio](../f306-service-mesh-com-istio.md) › [Gerenciamento de tráfego](f306-m04-gerenciamento-de-trafego.md)

← [Resumindo conceitos](../m04-gerenciamento-de-trafego/f306-m04-a03-resumindo-conceitos.md) · [Criando deploy canário manualmente](../m04-gerenciamento-de-trafego/f306-m04-a05-criando-deploy-canario-manualmente.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora chegou a hora de a gente colocar a mão na massa e começar e avançando para que você consiga entender a diferença de você tomar algumas decisões utilizando apenas o Kubernetes e quando você toma algumas decisões utilizando o Istio para conseguir ter mais granularidade no nível de precisão, vamos dizer assim, quando você está trabalhando aí com os seus serviços para gerenciar o seu tráfego, beleza? Então vamos fazer o seguinte, vamos aqui na tela do meu computador e se você está acompanhando o nosso curso, a gente fez um deploy, né? Nós fizemos um deploy aqui do nosso Nginx, tá? Então é um deployment chamado Nginx, tudo bonitinho aqui pra gente.

**[00:47]** O grande ponto em relação a esse deploy é o seguinte, eu quero fazer uma pequena modificação, eu vou mudar a imagem desse cara aqui. Então vou chegar nessa imagem, eu vou falar que é Wesley Williams barra Nginx traço AB. O que significa esse Nginx traço AB? Eu criei uma imagem do Nginx e escrevi assim full cycle A, legal? E se eu coloco dois pontos B com a tag B, vai aparecer full cycle B ali pra gente, só pra gente conseguir ter uma diferença aqui pra gente, legal? Agora que eu tenho esse deploy aqui, eu vou duplicar esse cara, vou colocar três pontinhos, vou colar aqui, e eu vou mudar o nome desse deployment pra Nginx B aqui pra mim. E eu vou colocar aqui esse cara com a tag B. Então significa que eu tenho dois deployments, um chamado Nginx e um outro deployment chamado Nginx B.

**[01:52]** Estou de bola? Mas tem uma coisa que você tem que prestar atenção, ambos os deployments, a match labels aqui dele tá app Nginx, app Nginx. Então o que significa? Apesar de esses pods eles serem gerenciados por deployments diferentes, todos eles têm as mesmas labels. Então o que significa? Significa que se eu criar um serviço, que é o que eu vou fazer agora aqui, vou colocar aqui um serviço, se eu criar um serviço agora chamado de Nginx traço serviço, o que que eu posso fazer? Eu vou colocar pra ele pegar todos os pods que tenham app igual Nginx. Então ele vai pegar todos os pods do meu deployment B e todos os pods do meu deployment A aqui pra mim. Legal? Então a gente sabe que a porta que a gente vai utilizar é a porta 8000, porque foi a porta que a gente configurou no nosso K3S. A target port, que é a porta dos containers, é a porta 80. E eu vou colocar uma outra porta aqui chamada de node port, como 30000, pra que quando acessar a porta 8000 do meu computador, eu seja redirecionado pra porta 30000 do meu pod, do meu serviço, e daí eu consigo acessar esse meu serviço.

**[03:11]** Pra que eu consiga fazer isso, eu vou ter que falar que esse tipo de serviço aqui meu é um load balancer. Legal? Então agora eu tenho dois deployments e um serviço, o serviço vai apontar para todos os pods, tanto do deployment 1, do deployment 2, do Nginx normal e do Nginx B, que a gente acabou de colocar. Então vamos dar um apply nesse cara aqui. Maravilha! Então ele já deve estar criando os pods aqui pra mim. Está inicializando aqui. Então ele vai inicializar o Nginx normal, vamos ver, vamos aguardar mais uns segundos.

**[04:01]** Ele está terminando, então vai ficar um Nginx B e um Nginx normal aqui pra gente. Outra coisa, eu posso dar um kubectl get service e eu vou ver o meu Nginx serviço aqui do tipo load balancer. Legal? Aqui está vendo que ele está pegando os IPs desses caras com a porta 8.000 e 30.000 aqui pra mim. Isso significa o que Wesley? Significa que se eu chegar aqui, dar um localhost porta 8.000, eu vou bater nesses serviços aqui pra mim. Pra ficar um pouco mais fácil, pra ver se ambos os caras estão funcionando, o que eu posso fazer? Eu posso chegar aqui e fazer o seguinte, até tem um comandinho aqui que eu já deixei meio nasco, coloco while true, daí eu vou dar um curl localhost 8.000, peço pra ele dar um sleep entre uma requisição e outra e agora vamos ver se ele começa a chamar esses caras. Então, full cycle A, full cycle B, full cycle A, então ele fica distribuindo o tráfego ali pra mim.

**[05:11]** Legal? Agora o grande ponto é, deixa eu deixar rodando isso aqui, se eu chegar aqui no meu Kiali, você vai perceber o seguinte aqui, você vai ver que eu tenho o tráfego que está vindo de um lugar desconhecido, porque eu tô acessando pelo meu computador e agora aqui você vai perceber que ele vai bater, se você olhar na legenda, o triângulo é o serviço, legal? E esse cara aqui é a APP. A APP significa que ela pode ter um ou mais workloads, que são os nossos pods, legal? Então isso é importante pra você entender. Então o que acontece, quando eu bato no meu indirect service, uma hora ele manda para um lado, uma hora manda para o outro lado e aqui tem mais ou menos, 50 por 51% das vezes está nesse, 50% das vezes está nesse cara aqui. Agora, a minha primeira questão que eu quero fazer aqui pra você é o seguinte, como que eu consigo saber qual desses caras é qual versão? Então isso aí é um ponto importante pra você se ligar. Por quê? O Istio, por padrão, ele consegue adivinhar o indirect service, ele consegue adivinhar esses caras, por quê? Porque ele parte do princípio que você está usando a tag chamada APP. Deixa eu colocar aqui, ele parte do princípio que você está usando a tag APP. E por conta disso, ele consegue reconhecer os nossos serviços, workloads, etc.

**[06:39]** Mas o Istio, ele consegue também verificar uma coisa muito bacana pra gente, que é a versão. Então se eu chegar aqui e colocar version, eu vou colocar aqui A, por exemplo, e vou chegar nesse outro cara aqui, e vou colocar a version B, o Kiali, ele vai me ajudar aqui agora. Deixa eu dar um apply nesses caras, pra ele fazer o deploy, e vou deixar já o WildTrue rodando aqui, uma hora ele vai começar a rodar as versões. Pode ver que ele deu uma caidinha aqui, enquanto provavelmente a gente só tinha um pod rodando, como a gente só tinha um pod rodando quando ele caiu, ficou offline. Por isso que é importante você ter pelo menos, no mínimo, duas réplicas pra que você evite qualquer tipo de downtime. Então o que acontece? Eu vou chegar agora no Kiali, cada 10 segundos ele altera, vamos aguardar aqui alguns momentos.

**[07:39]** Vamos lá, olha só que maravilha. Agora eu sei que quando eu bato no Indienex Service, eu vou bater no serviço A, depois aqui no serviço B. Provavelmente ele está com o tráfego meio atrasado, naquela hora, daqui a pouco já volta ao normal aqui. Então, mais ou menos 50 e 50, A e B aqui pra gente. Legal? O que a gente vai fazer agora, pessoal? No próximo vídeo, a gente vai utilizar recursos que a gente já tem no Kubernetes para tentar fazer uma espécie de deploy canário aí. Maravilha? Então esse vídeo vai ficar muito grande. Então, bora lá!

---

← [Resumindo conceitos](../m04-gerenciamento-de-trafego/f306-m04-a03-resumindo-conceitos.md) · [Criando deploy canário manualmente](../m04-gerenciamento-de-trafego/f306-m04-a05-criando-deploy-canario-manualmente.md) →
