---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "Gerenciamento de Sincronização"
aula: 1
titulo: "Introdução"
duracao: "04:13"
status: transcrita
conteudo_id: 1098
video_id: "d7df4f39-faac-43e0-ac04-e52e1d4957e4"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [Gerenciamento de Sincronização](dp18-m04-gerenciamento-de-sincronizacao.md)

← [Repositório como Setup do ArgoCD](../m03-primeiros-passos-no-argocd/dp18-m03-a10-repositorio-como-setup-do-argocd.md) · [Habilitando Sincronização Automática](../m04-gerenciamento-de-sincronizacao/dp18-m04-a02-habilitando-sincronizacao-automatica.md) →

## Conteúdo

Link para o repositório:

[https://github.com/KubeDev/web-color-deploy](https://github.com/KubeDev/web-color-deploy)

## Transcrição

**[00:00]** Fala aí, beleza? Seja bem-vindo, seja bem-vinda a mais esse capítulo aqui no nosso curso de GitOps e Argo CD. Esse capítulo aqui é o capítulo de gerenciamento de sincronização. Por que isso? No capítulo anterior, a gente viu mais sobre uma introdução no conceito de applications, os primeiros passos para sincronizar a nossa aplicação com o Argo CD, fazer com que o estado desejado lá no repositório seja o estado corrente no nosso cluster Kubernetes. A gente viu, inclusive, como utilizar os templates, Helm, Customize e também o arquivo YAML, mas a gente fez tudo isso de uma forma simples. Fizemos a sincronização de forma manual criamos ali o application mas todo o processo de atualização era feito manualmente tinha que ir ali e fazer a sincronização no painel web do Argo CD e cara tá longe de ser a melhor forma então esse capítulo que eu vou mostrar para você mais sobre sincronização automática. Nós vamos ver também sobre self-healing, como configurar o webhook para conseguir ter uma sincronização em tempo real.

**[01:13]** Então tem muita coisa para ver nesse capítulo. Mas antes da gente ir para as aulas mesmo, é importante você ter o ambiente criado na sua máquina. Ter tudo o que é necessário para poder fazer aqui as aulas então todo capítulo vai ter um ambiente inicial e eu vou te mostrar aqui o desse capítulo agora eu vou compartilhar aqui a minha tela e é importante você ter aqui um cluster kubernetes se eu vir aqui agora o clube CTL get nodes, eu tenho aqui um cluster Kubernetes criado. Esse cluster Kubernetes está rodando no AKS. Eu estou utilizando aqui o ambiente Azure. Estou rodando o cluster Kubernetes como um serviço. Você pode rodar no EKS, no GKE, DigitalOcean, local na sua máquina com o K3D ou o Kind, não importa.

**[02:06]** Pode rodar no datacenter também. O que importa é você ter um cluster Kubernetes rodando. Outro ponto importante também é ter já o Argo CD instalado. A gente já tem aqui um capítulo de instalação do Argo CD. Eu não vou mostrar isso em todos os capítulos, então aqui eu já tenho o Argo CD rodando no namespace Argo CD, certo? É a instalação simples, então você pode utilizar a instalação simples ou com alta disponibilidade, não tem problema, se você tiver qualquer dúvida na hora de instalar o Argo CD é só você voltar no capítulo de instalação, então você precisa ter Cluster Kubernetes com o Argo CD, é só você voltar no capítulo de instalação. Então você precisa ter Cluster Kubernetes com o Argo CD rodando. Onde está rodando? Não importa. Pode ser local, pode ser Azure Service, pode ser on-premise, não tem problema.

**[02:54]** Além disso, nós vamos utilizar também aqui um repositório para ter a base de verdade, para garantir a declaração do meu deployment do meu service para rodar aqui no caso eu vou utilizar aqui ó esse aqui como base que é o web color deploy ele tá lá no repositório do cubedev e como a gente vai atualizar aqui vai alterar o aqui a declaração do meu do meu depoimento aqui do meu arquivo de depoimento é importante você não utilizar direto esse repositório então faz um forte aqui ó vem aqui ó forte faz um forte bota na sua conta que nem eu estou fazendo aqui, para você conseguir utilizar aqui, fazer as alterações no manifesto, para ver realmente a coisa funcionando. Então, pega esse repositório como base e já faz o fork. Se você já assistiu os capítulos anteriores, pode ser que você já tenha o fork desse repositório, que é exatamente o que a gente utilizou também.

**[04:04]** Então, só verifica se a estrutura tá igual para a gente continuar aqui, fechado? Então agora com o ambiente configurado vamos para aula.

---

← [Repositório como Setup do ArgoCD](../m03-primeiros-passos-no-argocd/dp18-m03-a10-repositorio-como-setup-do-argocd.md) · [Habilitando Sincronização Automática](../m04-gerenciamento-de-sincronizacao/dp18-m04-a02-habilitando-sincronizacao-automatica.md) →
