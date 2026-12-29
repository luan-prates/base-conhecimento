---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Orquestração de Containers e Kubernetes"
aula: 3
titulo: "Kubernetes"
duracao: "06:04"
status: transcrita
conteudo_id: 625
video_id: "09de58d4-87ad-4635-8d7d-866c82b24ae4"
temas: []
---

# Kubernetes

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Orquestração de Containers e Kubernetes](dp06-m01-orquestracao-de-containers-e-kubernetes.md)

← [Por que você precisa de um orquestrador ?](../m01-orquestracao-de-containers-e-kubernetes/dp06-m01-a02-por-que-voce-precisa-de-um-orquestrador.md) · [VMs x Kubernetes](../m01-orquestracao-de-containers-e-kubernetes/dp06-m01-a04-vms-x-kubernetes.md) →

## Transcrição

**[00:00]** Então agora vamos falar um pouco mais sobre o Kubernetes. O Kubernetes foi criado em 2014 pelo Google. Sim, pelo Google. Essa grande referência que a gente tem aí de tecnologia. O Google trabalha com containers há muito tempo. Inclusive o Kubernetes não foi o primeiro projeto do Google para orquestrar containers, antes dele tinha o projeto chamado Borg, que fez depois ser evoluído para o Kubernetes. E você consegue ver essa história melhor do Borg, da criação do Kubernetes, as necessidades que o Google tinha para executar containers e aplicações para criar o Kubernetes, você consegue ver isso no livro de SRE do Google, onde eles explicam sobre o cargo de engenharia de confiabilidade.

**[00:52]** Então, o VAP está aparecendo em algum lugar aqui na tela. Vou botar aqui do lado, aqui, para aparecer a capa. Eu recomendo muito que você leia, porque não só explica sobre essa necessidade do Google, mas fala sobre as práticas de SRE. E, além disso, o projeto foi aberto e doado para a Linux Foundation em 2015, ou seja, o Google criou em 2014 o Kubernetes, abriu o código e doou para a Linux Foundation, a fundação que cuida do Linux. E a Linux Foundation criou a Cloud Native Compiling Foundation, a CNCF, que é uma fundação que cuida de diversos projetos também, mas com foco em executar aplicações e soluções de nuvem, aplicações cloud, aplicações nativas de nuvem.

**[01:49]** Então, eu aconselho muito que você estude e entenda mais sobre a CNCF, vai ter um vídeo aí daqui a pouquinho nesse mesmo capítulo. Então, em 2015, o projeto foi aberto e doado para a CNCF. Então, o Kubernetes, ele é um projeto open source. Você pode executar ele em qualquer lugar, você não vai ter que pagar nada para isso. Você pode pegar, alterar o código, utilizar sem problema nenhum. O nome Kubernetes vem do grego, que traduzindo significa piloto ou timoneiro. Por isso que tem a ideia do timão, que conduz a embarcação, que transporta containers. Então, além disso, também as sete pontas do Leme representam o nome dele, simbolizam o nome que ele tinha de projeto, que era Project Seven of 9. Ou seja, tinham nove projetos e ele era o sétimo.

**[02:47]** E o Kubernetes é a ferramenta fantástica que tem todos esses recursos de orquestração de containers e necessidades para executar aplicações de forma escalável, resiliente, que eu falei antes. Eu tenho a capacidade de escalar verticalmente e horizontalmente os nossos containers, criar réplicas ali do container, mas você também pode aumentar o poder computacional, a gente vai ver isso depois. Além disso, eu tenho o elemento de Service Discovery, o ponto único de comunicação e balanceamento de carga entre as réplicas. Então, eu tenho ali um ponto onde eu vou me comunicar para acessar os meus containers, que na verdade são executados em pods. A gente vai ver isso depois também.

**[03:33]** Eu tenho gerenciamento de configuração baseado em variáveis de ambiente, variáveis de... opa! Baseados em arquivos também. Eu tenho diversas formas de configurar as minhas aplicações também utilizando segredos, secrets, dados criptografados. Além disso, também eu tenho elementos para gerenciar a atualização da minha aplicação. Então, eu tenho gerenciamento de configuração, self-discovery, self-healing, eu consigo ensinar o Kubernetes para ele verificar a saúde dos meus containers e restatar caso seja necessário e o mais interessante do Kubernetes que na minha opinião é o que faz ele dominar o mercado é que ele não é só um orquestrador de containers.

**[04:31]** Por ele ser extremamente flexível, open source e capaz de ser otimizado, você consegue otimizar o Kubernetes trabalhando com controladores. A gente vai falar mais sobre controladores mais na frente. Isso torna o Kubernetes uma ferramenta que serve não só para a sua execução de aplicação, para você gerenciar os seus containers, mas também como solução de plataforma. Você consegue estender o comportamento do Kubernetes e trazer diversas soluções, não só para as suas aplicações, para o gerenciamento da sua infraestrutura e facilitar o ciclo de vida e o desenvolvimento de software. Então, cara, o Kubernetes está muito à frente de outras ferramentas de mercado em relação a isso. É claro que isso traz complexidade, mas você está aqui no curso de Kubernetes para aprender todas essas complexidades e conseguir fazer maravilhas com o Kubernetes.

**[05:27]** Fora que ele é a ferramenta mais utilizada hoje no mercado. É só você ir no LinkedIn que você vai ver as diversas oportunidades que você vê, a quantidade de vagas que pede o uso e o conhecimento de Kubernetes. Agora, como é que é esse negócio do Kubernetes? Como é que funciona o Kubernetes em relação a máquinas virtuais? A gente tem o modelo que a gente já falou de máquinas virtuais e temos também o modelo de Kubernetes. Como é que funciona esses dois? Qual é a diferença de cada um deles? Eu vou explicar em seguida.

---

← [Por que você precisa de um orquestrador ?](../m01-orquestracao-de-containers-e-kubernetes/dp06-m01-a02-por-que-voce-precisa-de-um-orquestrador.md) · [VMs x Kubernetes](../m01-orquestracao-de-containers-e-kubernetes/dp06-m01-a04-vms-x-kubernetes.md) →
