---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Helm"
aula: 1
titulo: "Introdução"
duracao: "05:09"
status: transcrita
conteudo_id: 171
video_id: "50658ec5-666a-4200-a7cb-1bf9371867eb"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Helm](dp15-m23-helm.md)

← [Alteração no manifesto do Ingress](../m22-expondo-a-sua-aplicacao-com-ingress/dp15-m22-a10-alteracao-no-manifesto-do-ingress.md) · [Instalação](../m23-helm/dp15-m23-a02-instalacao.md) →

## Transcrição

**[00:00]** Depois de ter visto todo esse funcionamento do Kubernetes, todos os elementos que fazem parte de um deploy no Kubernetes, toda essa questão de segurança que nós temos, Ingress Control, Service Account, eu não preciso dizer que fazer o deploy no Kubernetes é um pouquinho complexo. Eu tenho muitos objetos envolvidos e esquecer algum deles pode me gerar algum problema aí chega a questão que você me pergunta, pô Fabrício não tem nada que melhore aí esse processo de entrega das minhas aplicações? tem, existe uma ferramenta para gerenciamento de aplicações, gerenciamento de pacotes chamada Helme e o que que o Helme faz a mesma coisa que por exemplo o apt-get faz no Debian ele é um gerenciador de pacotes com ele eu consigo instalar as minhas aplicações com muito mais simplicidade porque ele trabalha baseado em templates.

**[01:05]** Eu crio um template para a minha aplicação, que aqui eu chamo de chart. Então, eu crio um chart para a minha aplicação e baseado nesse chart, eu faço a minha entrega no ambiente Kubernetes. E esse chart, como ele é baseado em templates, eu consigo customizar essa entrega. Como ele é baseado em templates, eu consigo customizar essa entrega, eu consigo otimizar isso dependendo dos valores e do ambiente que eu estou trabalhando. E isso me dá muito mais velocidade nas entregas. Mas como é que funciona o Helm? e a partir dela eu posso criar o meu chart, eu posso fazer a instalação de alguma aplicação no meu Kubernetes, que eu posso utilizar ele inclusive para instalar elementos como Prometheus, Nginx English Controller, qualquer elemento desse eu posso utilizar o Helm para fazer a instalação. Isso me torna muito mais produtivo na hora de entregar aplicações no Kubernetes.

**[02:11]** Mas eu tenho lá o meu Helm Série I. Tenho o repositório de elementos de charts. Então eu trabalho sempre com algum repositório do Helm Eu tenho repositórios oficiais Tenho repositórios de vários players de mercado De vários produtos Eu vou adicionando eles no meu Helm Assim como eu faço com o Debian Eu vou adicionando repositórios Dou um apt-get update E ele atualiza a minha lista de aplicativos de aplicações que eu posso instalar no realme mesma coisa vou adicionar um repositório vou atualizar a lista e eu tenho lá opções de elementos para instalar no meu kubernetes e depois do repositório eu tenho o chars propriamente dito que é o meu template ali para criar a minha aplicação e sempre que eu crio a minha aplicação eu tô gerando uma release então toda a instalação que eu crio no kubernetes que vem de um elemento de um chart do realme eu tô criando uma release então eu posso ter várias releases da mesma aplicação, sem problema nenhum.

**[03:26]** Eu posso ter releases em namespaces diferentes, também posso fazer isso. E o legal também do Helm é que eu posso não só instalar aplicações, como eu também posso atualizar. E também, atualizando, eu consigo voltar versões, assim como eu faço com o kubernetes então ele é um gerenciador de pacotes e também gerenciador de versão desses pacotes então isso vai me dar uma flexibilidade e uma produtividade gigante quando você estiver trabalhando com aplicações kubernetes e para você criar o seu chart você vai criar templates do seu deploy. Você vai pegar algum deploy seu e vai criar otimizações baseadas em templates que o Helmet dá.

**[04:16]** Que, na verdade, são templates da linguagem Go. E, além disso, eu tenho alguns objetos que eu consigo trabalhar na hora de criar os meus templates. Eu tenho o objeto de release, que tem os dados da minha release, da minha instalação, eu tenho o veloz, que vai pegar os valores lá do meu arquivo de veloz do meu chart, e eu tenho ali também outros que são os files, eu tenho também os dados do chart, que são os files, eu tenho também os dados do chart, tenho esses objetos para poder trabalhar na criação dos templates do meu chart. Beleza? Então, foca aqui, eu preciso ter um repositório, eu tenho que ter um chart, e eu também tenho que ter os valores de otimização da minha release.

**[05:03]** Beleza? E também tenho a minha release. Então, chega de papo, vamos dar uma olhada como é que funciona o Helm.

---

← [Alteração no manifesto do Ingress](../m22-expondo-a-sua-aplicacao-com-ingress/dp15-m22-a10-alteracao-no-manifesto-do-ingress.md) · [Instalação](../m23-helm/dp15-m23-a02-instalacao.md) →
