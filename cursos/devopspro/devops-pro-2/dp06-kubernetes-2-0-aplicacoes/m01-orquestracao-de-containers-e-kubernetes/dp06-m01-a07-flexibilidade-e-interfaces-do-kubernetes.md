---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Orquestração de Containers e Kubernetes"
aula: 7
titulo: "Flexibilidade e Interfaces do Kubernetes"
duracao: "06:34"
status: transcrita
conteudo_id: 629
video_id: "f0f4dcd6-67ea-46ba-9503-3afa5ad1e8ec"
temas: []
---

# Flexibilidade e Interfaces do Kubernetes

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Orquestração de Containers e Kubernetes](dp06-m01-orquestracao-de-containers-e-kubernetes.md)

← [Arquitetura do Kubernetes](../m01-orquestracao-de-containers-e-kubernetes/dp06-m01-a06-arquitetura-do-kubernetes.md) · [O que é e como funciona o Kubernetes HA?](../m01-orquestracao-de-containers-e-kubernetes/dp06-m01-a08-o-que-e-e-como-funciona-o-kubernetes-ha.md) →

## Transcrição

**[00:00]** Bom, eu falei com você aqui no vídeo anterior sobre a arquitetura do Kubernetes sobre o lance de interfaces, que inclusive o Kubernetes utiliza uma interface de comunicação com o container runtime para poder criar os containers, gerenciar ele, saber o que está acontecendo e tudo mais. Então, o Kubernetes, por ele ser extremamente flexível, ele permite que algumas responsabilidades, algumas funções dele não sejam exercidas pelo próprio Kubernetes, e sim por ferramentas de terceiros. E aí você tem essas interfaces de comunicação para poder ter a compatibilidade, fazer com que o Kubernetes saiba conversar com os recursos. O primeiro deles, que eu acabei falando na no vídeo anterior quando falei sobre a arquitetura do kubernetes foi o cr e o cr e é o container runtime interface é a interface de comunicação do kubernetes com container runtime e aí graças a isso eu posso utilizar diversas opções hoje no mercado de container runtime eu posso utilizar o containerd eu posso utilizar aqui é outro que é o cryo e por aí vai esses aqui são os mais conhecidos mas por conta dessa interface de comunicação eu consigo fazer com que o cuba se comunique aqui com o container runtime e aí eu consigo até essa flexibilidade de escolher qual container runtime eu vou utilizar e aí você pode estar se perguntando por favor mas o doc o doc ele

**[01:41]** por muito tempo foi o container runtime do Kubernetes ele foi o único container runtime que o Kubernetes trabalhava ele era acoplado né E aí depois surgiu container runtime interface rolou esse desacoplamento e o que que acontece o Docker em si ele não implementa o container runtime interface antigamente ainda tinha um projeto que ficava ali fazendo o meio de campo, fazendo a tradução do Docker com o CRI, que era o Docker Chim, e aí existia essa compatibilidade. Mas a partir da versão, acho que 1.20 ou algo assim, esse projeto foi descontinuado e parou de ter essa compatibilidade. Mas isso não é um problema, porque, como você sabe, nós temos a Open Container Initiative, que tem ali os padrões para criação e execução de containers do mercado.

**[02:38]** Inclusive, você que assistiu a aula de Docker, sabe que dentro do Docker D, do Docker D, eu tenho o container D. Então, qualquer imagem que você crie com o Docker, qualquer container que você execute ali, você vai conseguir fazer isso no Kubernetes também, porque existe essa compatibilidade. Então, relaxa, não precisa se preocupar em relação a isso. Relaxa, não precisa se preocupar em relação a isso. Uma outra interface que eu tenho aqui no Kubernetes é o CNI, que é o Container Network Interface. Esse cara vai fazer a comunicação com a ferramenta, o software, que vai fazer o gerenciamento de containers, ou melhor, o gerenciamento de rede de containers aqui do Kubernetes.

**[03:27]** É aí que vai provisionar IP para o meu pod, vai gerar toda essa comunicação. E aí, eu tenho aqui no mercado diversas soluções. Eu tenho a WaveNet, eu tenho também aqui o Calico, certo? Eu tenho também o Flico, certo? Eu tenho também o Flannel, certo? Eu tenho aqui diversas opções no mercado que me ajudam aqui em relação à criação da minha comunicação de rede aqui do Kubernetes. Você pode escolher qualquer um deles e sair aí utilizando. É claro, cada um tem as suas particularidades, cada um vai ter os seus comportamentos, vai ter a sua melhor definição de onde utilizar e onde não utilizar, mas de uma forma geral você pode escolher o que te atende melhor, o que você conhece e vai funcionar numa boa, porque ele tem essa interface de comunicação.

**[04:24]** E o outro aqui, a outra interface, é o CSI. É o Container Storage Interface. É a interface que vai fazer com que o Kubernetes se comunique com ferramentas de storage, de armazenamento de dados, de volumes. Então, aqui você pode utilizar diversos serviços. Você pode utilizar o da AWS, você pode utilizar aqui do Google, certo? Você pode utilizar aqui do Google, você pode utilizar do Azure, com diversos serviços de cloud providers aqui para você fazer essa comunicação e criar aí o mecanismo de persistência utilizar e volumes no cloud provar você pode utilizar também soluções on-premise como Gluster como o on-board longa eu vou confessar para você que eu não vou escrever aqui porque eu não lembro como escreve mas é uma ferramenta é uma ferramenta da Rancher. Deixa eu colocar aqui, Longhorn Rancher.

**[05:29]** Deixa eu procurar aqui. Rancher. Está aqui. Beleza. Aqui, essa ferramenta, ela trabalha em cenários on-premise e você consegue trabalhar com ele aqui também, porque ele implementa o CSI. Então, graças a essas interfaces de comunicação que o Kubernetes tem, eu consigo ter essa flexibilidade. É claro, tem outros conceitos também que me fazem eu ter essa flexibilidade, que é o gerenciamento baseado em controles, eu ter custom resource definition, outros elementos que você vai ver mais para frente. Mas é importante você saber que esses caras aqui existem, como funcionam. Fabrício, como é que eu faço para fazer esse setup aqui e definir tudo isso no Ambient On-Premise?

**[06:16]** Você vai lá no nosso curso de Kubernetes Administração, que lá você vai aprender como lidar com essas interfaces na hora de fazer o setup do seu cluster Kubernetes. Certo? Mas agora, vamos entender mais como eu consigo criar um cluster Kubernetes.

---

← [Arquitetura do Kubernetes](../m01-orquestracao-de-containers-e-kubernetes/dp06-m01-a06-arquitetura-do-kubernetes.md) · [O que é e como funciona o Kubernetes HA?](../m01-orquestracao-de-containers-e-kubernetes/dp06-m01-a08-o-que-e-e-como-funciona-o-kubernetes-ha.md) →
