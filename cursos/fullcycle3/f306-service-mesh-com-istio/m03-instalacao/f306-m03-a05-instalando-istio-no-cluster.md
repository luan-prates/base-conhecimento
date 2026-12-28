---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Service Mesh com Istio"
modulo: "Instalação"
aula: 5
titulo: "Instalando istio no cluster"
duracao: "09:22"
status: transcrita
conteudo_id: 7047
video_id: "682b08c3-c9a2-4bda-bd31-cf82e01bd52f"
temas: []
---

# Instalando istio no cluster

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Service Mesh com Istio](../f306-service-mesh-com-istio.md) › [Instalação](f306-m03-instalacao.md)

← [Instalando istio ctl](../m03-instalacao/f306-m03-a04-instalando-istio-ctl.md) · [Injetando sidecar proxy](../m03-instalacao/f306-m03-a06-injetando-sidecar-proxy.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No vídeo anterior a gente fez a instalação do Istio CTL, para que a gente fique cada vez mais prontos aí para fazer a instalação do Istio no nosso cluster Kubernetes, que está rodando aqui na nossa máquina. Legal? Como que nós vamos fazer, no final das contas, para que nós fazamos esse processo de instalação? Deixa eu falar uma coisa para vocês. Eu sou um cara que, obviamente, eu leio documentação, eu recomendo todo mundo para ler documentação, mas eu não gosto de ficar rodando o tempo inteiro documentação na cara dos nossos alunos. Porém, alguns passos de instalação são importantes eu mostrar para você, inclusive mostrar para você onde que você acha algumas informações.

**[00:45]** Então, por conta disso, agora eu vou voltar naquela documentação do Istio para te mostrar algo que é bem importante, que ele mostra ali no processo de instalação. Maravilha? Então, vamos dar uma olhada. Seguinte, pessoal, agora deixa eu voltar aqui naquela página que a gente estava. A gente já tem o Istio CTL instalado, configuramos a variável de ambiente. Então, o que eu quero mostrar agora para vocês é algo que a gente chama de configuration profile. Vou até abrir uma nova aba aqui para ficar um pouco mais claro aqui para vocês. Nesta aba aqui, ele mostra que quando nós formos utilizar o Istio CTL, a gente pode escolher diversos tipos de perfis e dependendo de cada perfil que você instalar, o que vai acontecer, ele vai instalar o Istio com mais ou menos coisas.

**[01:37]** Por isso que a gente tem esse perfil. Então, o que acontece aqui? Se você dar uma olhada aqui, essa tabela que eu quero te mostrar. Aqui são os perfis que você tem do Istio. Wesley, para que eu tenho esse perfil? De acordo com o perfil que eu escolher, ele vai aplicar aqueles arquivos YAML diferentes para a gente. Então, o que acontece? Por padrão, se você der um Istio install, ele vai querer instalar para você o Istio D, que é o que a gente precisa. Não tem como, o Istio D é a base do Istio. Tudo que vai rodar em cima do Istio vai rodar em cima do Istio D. E aqui, a gente tem um recurso chamado de Ingress Gateway. O Ingress Gateway, basicamente, ele vai nos ajudar a fazer o quê?

**[02:25]** A você conseguir liberar alguma porta do seu cluster para a pessoa conseguir cair ali no serviço do Istio. E daí, a gente vê como que a gente vai tratar esse serviço, as rotas, os virtual services, etc. Mas, de forma geral, o Ingress Gateway, ele vai trabalhar como se fosse o processo de ingresso. E a gente tem o Egress Gateway, que a gente consegue bloquear ou liberar como que da nossa máquina, do nosso cluster, da nossa aplicação, aonde ele vai poder acessar. Uma é a entrada, a outra é a saída. Então, a gente tem esse perfil default, que normalmente a gente tende a instalar, porque já bem que o Ingress, o Egress, raramente a gente usa de forma geral.

**[03:13]** Eu nunca utilizei o Ingress, obviamente, para aplicações que você quer ter mais controle, garantir que ela não vai consultar de forma alguma ou algum ambiente externo as políticas de egresso. Realmente, elas são bem importantes. Então, quando a gente usa a demo, você tem essas opções. Quando você usa o default, você tem essas duas opções. Uma coisa bem interessante, só para você saber. Antigamente, quando você trabalhava com o issue e você dava um demo, ele tinha um trilhão de recursos que ele vinha instalado. Agora, aqueles recursos agora são add-ons. E agora, basicamente, o que você tem são os core components que você vai trabalhar com isso. De qualquer forma, a gente vai fazer o nosso processo de instalação.

**[04:03]** O default. Somente uma coisa interessante, como que eu consigo fazer a instalação do default ou como que eu escolho um outro profile? É basicamente isso aqui, galera. Quando eu estou instalando o Istio, rodando o Istio, eu dou um Istio CTL, eu tenho a opção de passar uma flag para a gente conseguir trabalhar com o profile. O profile, eu falo qual é o profile que eu quero trabalhar. Se é o demo, se é o profile default, etc. O default você não precisa passar, porque ele é default. Então, se você olhar aqui, até nessa doc dele, ele mostra. "--7 profile="demo", por exemplo.

**[04:49]** O "-y", é para ele instalar automaticamente para você, sem ficar fazendo muita pergunta. Nesse nosso caso, a gente vai trabalhar com o default mesmo. Então, a gente vai ter o Ingress e a gente vai ter o IstioD para ser instalado. Então, vamos lá. Primeira coisa que a gente vai trabalhar. Então, vamos lá. O que eu vou fazer? Eu vou dar um Istio CTL. Install. E eu vou dar um Enter aqui, nesse momento. E ele vai falar agora aqui. Isso vai instalar o Istio 1.94. Nesse momento, a gente está usando 1.94. O profile que você vai utilizar vai ser... O que você vai instalar? Você vai instalar o IstioCore com o IstioD. E também o IngressGateway, que o Istio possui. Você quer continuar com esse processo?

**[05:36]** Eu vou dar um Yes. Se eu passasse o "-y", ali no processo de instalação, ele não ia fazer o Yes. Legal? Então, deixa eu colocar um Y aqui. E ele vai fazer a instalação aqui do Istio para a gente. Como está rodando nossa máquina, normalmente isso aqui vai rodar bem rapidinho. Quando você está rodando em um server, na nuvem, se o seu server não for bom, ele demora um pouquinho mais para instalar. Já adianto aqui para você. Mas, de forma geral, não há muito problema, de alguma dificuldade para instalar o Istio, de forma geral, na sua máquina. Legal? Então, agora o Istio está instalado aqui no nosso computador.

**[06:21]** Nosso computador não, né? No nosso cluster que está rodando. E eu vou fazer o seguinte agora. Eu vou dar um kubectl get pods. Você vai ver que eu não tenho nenhum pod rodando no meu namespace default. Mas, se eu der um kubectl get ns de namespace, você vai ver que agora eu tenho um namespace chamado Istio System. Esse Istio System aqui, o que ele faz no final das contas? É um namespace onde ele instala as paradas do Istio. Então, se eu der um kubectl get pods, menos n Istio System, olha só o que ele vai trazer aqui para mim. Ele vai trazer aqui para mim um Istio D, rodando bonitão.

**[07:09]** E ele vai trazer aqui para mim o Istio Ingress Gateway. Wesley, o que são essas paradas aqui? Meu, é coisa do K3S. Você ignora. Simplesmente ignora essa paradinha aqui. Ele cria essas paradas mesmo e está tudo bem. Você não vai ter problema com Istio. Com Istio, né? Com Istio. Se eu der um kubectl get service, você vai ver que eu tenho o serviço do Kubernetes. E se eu der um get service menos s Istio-System, você vai ver agora aqui que eu tenho um cluster IP que está rodando basicamente um serviço do Istio D. Mas o mais importante aqui no final das contas, o Istio Ingress Gateway, que aqui é o ponto de entrada.

**[07:55]** E ele já tem algumas portas liberadas por padrão para mim, que é a 80 e a 443. Ele tem essa 5021 aqui também. A 021, a 15012 e etc. Mas aqui, somente para você saber, essa aqui é do gRPC. Então, o que vai acontecer aqui para a gente? Eu consigo agora... Está vendo essa outra porta aqui, 31578? Essa porta é a porta do NodePort. Então, se eu chegar no Node da minha máquina e tentar bater nessa porta aqui, eu vou conseguir cair nesse Ingress Gateway do Istio. Aquilo que eu falei para você aquela hora, quando a gente estava instalando o K3S, é se eu criar agora um serviço rodando na porta 30.000, quando eu acessar a porta 8.000 da minha máquina, eu vou cair nesse serviço, porque a gente fez aquele binding ali.

**[08:47]** Maravilha? Então, era basicamente isso que eu queria mostrar. A gente fez a instalação do Istio agora. Próximo passo que a gente vai fazer, a gente vai dar uma brincada com alguns pontos. Inclusive, a gente vai falar sobre uma label que a gente tem que utilizar para que o Istio injete aquilo que a gente falou, que é o nosso Sidecar Proxy. Legal? Então, fica ligado no próximo vídeo, porque você vai entender como que o Istio consegue colocar esse Sidecar Proxy junto com todos os nossos pods, os nossos deployments. Beleza? Então, vamos que vamos!

---

← [Instalando istio ctl](../m03-instalacao/f306-m03-a04-instalando-istio-ctl.md) · [Injetando sidecar proxy](../m03-instalacao/f306-m03-a06-injetando-sidecar-proxy.md) →
