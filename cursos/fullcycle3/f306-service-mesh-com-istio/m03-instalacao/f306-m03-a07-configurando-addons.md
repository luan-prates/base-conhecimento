---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Service Mesh com Istio"
modulo: "Instalação"
aula: 7
titulo: "Configurando addons"
duracao: "07:16"
status: transcrita
conteudo_id: 7049
video_id: "9695ca9f-cc2a-4cde-a8d4-2de0e66d5e29"
temas: []
---

# Configurando addons

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Service Mesh com Istio](../f306-service-mesh-com-istio.md) › [Instalação](f306-m03-instalacao.md)

← [Injetando sidecar proxy](../m03-instalacao/f306-m03-a06-injetando-sidecar-proxy.md) · [Falando sobre gerenciamento de tráfego](../m04-gerenciamento-de-trafego/f306-m04-a01-falando-sobre-gerenciamento-de-trafego.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente vai instalar mais algumas paradinhas aqui para a gente conseguir trabalhar com o Istio, legal? Na realidade o Istio em si já está instalado, Sidecar já está instalado, tudo que a gente fizer agora já está passando por essas configurações do Istio e a gente já poderia estar usando o Istio de forma geral. Mas eu quero a todo momento ter um maior nível de observabilidade para eu saber tudo que está acontecendo no meu cluster de forma geral. E para isso, o Istio tem algumas ferramentas, existem ferramentas que integradas com o Istio conseguem gerar um resultado muito bacana para a gente. Uma dessas ferramentas é o Kiali. O Kiali consegue fazer com que a gente tenha um mapa de todos os nossos pods, de nossos serviços, rodando ali para a gente em tempo real. A gente consegue ver como que esse camarada está se comunicando e a gente consegue inclusive ver quais são as regras de rede dos serviços e como que o Istio está aplicando essas regras ali em cada ponto, legal? E por conta disso a gente vai fazer a instalação desse cara aqui para deixar tudo pronto. Também o Istio tem outros add-ons que você pode utilizar, como o Prometheus para ele começar a pegar os dados para fazer esse gerenciamento. Você tem o Grafana, você tem o Jaeger para conseguir rastreabilidade, o Grafana você consegue criar dashboards também para acompanhar muita coisa. Então a gente vai fazer a instalação desses caras porque aos poucos a gente vai poder abrir esses dashboards para a gente tirar algumas conclusões, inclusive para que você consiga entender e ver isso na prática acontecendo

**[01:44]** também. Beleza? Então bora, vamos fazer isso, você vai ver que é bem simples também. Seguinte, meu povo, naquela mesma página de Get Started, eu não vou utilizar esses exemplos padrão que vem no Istio, mas eu quero mostrar aqui para vocês de onde que eu estou tirando, em qual GitHub que eu estou tirando. Tem inclusive na documentação, View the Dashboard. Então, se você olhar aqui, ele está falando que ele tem several different telemetry applications, então se você entrar nesse link aqui, several, você vai cair basicamente nesse GitHub, onde nós temos aqui esses addons. Então por padrão ele tem o Grafana, o Jaeger, o Kiali e o Prometheus. A gente vai instalar todos esses caras aqui para a gente brincar, lembrando que quando você estiver em produção, rodando, não necessariamente você vai ter esses caras instalados, vai ser opcional aí no seu caso, mas normalmente você vai querer ter sim. Então vamos lá, como é que eu vou instalar esses camaradas? Eu posso fazer de duas formas. Uma forma é clonar esse repositório inteiro, entrar ali e dar um kubectl apply-f e rodar todos esses caras, coisa que eu pessoalmente não gosto de fazer. Então o que eu vou fazer aqui? Eu vou fazer um trabalho bem sofisticado, fica olhando, eu vou clicar aqui, vou abrir uma nova aba, vou clicar aqui no raw, vou copiar, opa, não vou copiar esse controle, vou copiar aqui na minha barra de endereço, vou chegar no meu VSCode, vou dar um kubectl apply-f e vou aplicar esse camarada aqui.

**[03:23]** Legal? Então essa é a primeira tarefa que eu vou fazer. Segunda tarefa, eu vou fazer isso para os outros caras também. Então eu vou fazer agora isso para o Kiali. O Kiali, normalmente, eu acho que se o Prometheus não terminou de instalar tudo, o Kiali pode dar algum errinho, mas qualquer coisa a gente reaplica ele aqui. Kubectl apply-f, vou rodar aqui o Kiali. É, deu um errinho aqui, monitor. Deixa eu dar um enter aqui. Foi! Show de bola! Agora a gente vai fazer isso também aqui com o Jaeger. Eu vou deixar ele rodando, apesar que a gente não vai usar ele para a gente dar uma passada, mas a gente dá uma olhada nesse cara. Kubectl apply-f, vou passar aqui com o Jaeger e depois, por último, eu vou fazer com o Grafana. Esse cara é bem bacana mesmo. Vou copiar aqui, vou dar um kubectl apply-f. Show de bola! Instalados esses caras aqui para a gente agora aqui. Então com isso, pessoal, a gente já tem a instalação desses caras. Kubectl, get pods. Opa, só tem o indinext, por quê? Porque eu dou um get namespace e agora vamos ver o que tem no Istio system. Kubectl,

**[05:04]** get po-n Istio system. E agora aqui, tem o Grafana, Jaeger, Kiali, Prometheus aqui instalado aqui para mim. Legal então? Eu tenho tudo que eu estava precisando, que eu estava querendo aqui. Show! Agora Wesley, como que eu consigo ver esses caras aí em funcionamento? Seguinte, mesmo na própria documentação aqui, você vai ver que nós temos um comando que se a gente rodar, que é o istio-ctl dashboard-kiali, ele vai abrir já o dashboard de forma autenticada ali para a gente. Então, o que eu vou fazer? Vamos aqui no nosso Visual Studio Code, istio-ctl dashboard-kiali, vou dar ele vai abrir uma nova janela aqui para mim e eu vou cair logado aqui no Kiali. Legal? E agora eu estou feliz e contente, porque eu estou nesse dashboard, eu posso aqui, ele só está pegando o que está recebendo o tráfego, né? Então, tem node parado, né? Então, vou clicar display idle nodes também, só para a gente ver aqui. Então, a gente tem o service do Kubernetes, o que é em triângulo é o service e o que é redondinho aqui é o deployment, tá? Então, eu consigo ver o version of epigraph, consigo ver só service, consigo ver só app, aqui para a gente, eu tenho legenda. Mais tarde, nos próximos vídeos, a gente vai dar uma boa olhada, esse cara vai ser fundamental para a gente fazer muita coisa aqui, tá? De uma forma ou de outra, a gente já está com o Kiali funcionando

**[06:49]** aqui para a gente. Maravilha? Então, vamos que vamos, meu povo, porque tem muita coisa para a gente ver de Istio, a gente só está começando, a gente só está aquecendo os motores e instalando as coisas, porque daqui a pouco a gente vai começar a pegar as principais features do Istio e começar a usar, mostrar, demonstrar, aparecer e entender os conceitos aí para vocês. Um grande abraço, tudo de bom e até o nosso próximo vídeo.

---

← [Injetando sidecar proxy](../m03-instalacao/f306-m03-a06-injetando-sidecar-proxy.md) · [Falando sobre gerenciamento de tráfego](../m04-gerenciamento-de-trafego/f306-m04-a01-falando-sobre-gerenciamento-de-trafego.md) →
