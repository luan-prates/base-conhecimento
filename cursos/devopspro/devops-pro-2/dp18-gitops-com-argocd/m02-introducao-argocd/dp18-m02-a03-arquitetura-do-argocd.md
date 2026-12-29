---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "Introdução ArgoCD"
aula: 3
titulo: "Arquitetura do ArgoCD"
duracao: "04:34"
status: transcrita
conteudo_id: 1052
video_id: "0f6a0604-85bc-4116-893b-5c31822e57c3"
temas: []
---

# Arquitetura do ArgoCD

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [Introdução ArgoCD](dp18-m02-introducao-argocd.md)

← [Introdução ao ArgoCD](../m02-introducao-argocd/dp18-m02-a02-introducao-ao-argocd.md) · [Instalação do ArgoCD - Manifestos](../m02-introducao-argocd/dp18-m02-a04-instalacao-do-argocd-manifestos.md) →

## Transcrição

**[00:00]** Agora eu quero falar com você sobre a arquitetura do Argo CD, mas não dá para falar de arquitetura sem a gente desenhar aqui para visualizar melhor. Então vamos aqui para o dashboard. E o primeiro componente do Argo CD é o API Server. Ah, Fabrício, mas o Kubernetes tem um API Server. Sim, o API Server do Kubernetes serve como ponto de comunicação com o cluster Kubernetes. O API Server do Argo CD é utilizado como ponto de comunicação com o Argo CD. Então, se você executar uma linha de comando para se comunicar com o Argo CD, a interface web do Argo CD utiliza aqui o API server dele para fazer toda a comunicação com o Argo CD, certo?

**[00:53]** Depois do API server, eu tenho o repository server. Aqui, repository server. E o que é esse cara? É o serviço que vai obter os dados do repositório Git, vai fazer, tudo que você definir para ser utilizado como base de verdade, obter esses dados do repositório e transformar em um deploy. Pô, Fabício, mas como assim transformar em um deploy?

**[01:40]** Que transformação é essa? Quando eu trabalho com Argo CD, eu posso utilizar diversas formas que eu falei. O manifesto em YAML, JSONet, Helm e também o Customize. Então, o Repository Server ele vai pegar ali o Helm, vai pegar o Customize e por aí vai e fazer essa transformação. Vai transformar esse cara no manifesto puro e armazenar essas informações em cache. E quando a gente fala em cache, eu tenho também aqui um outro componente que vai fazer parte aqui da solução, que é o Redis, que é um banco em memory, amplamente utilizado no mercado para manter esses caches dos manifestos e ter cada vez mais performance. Então, eu vou bater aqui no API Server, o Repository Server vai estar pegando as informações do repositório Git e vai armazenar aqui no Redis para ter esses manifestos gerados.

**[02:48]** E eu tenho também aqui um outro componente que é o Application Controller. Esse cara vai pegar os manifestos que o Repository Server criou e vai aplicar. que o Repository Server criou e vai aplicar. Ele que vai ser o responsável por consolidar esses manifestos com o meu ambiente. Então, quem aplica realmente as informações que estão lá no meu repositório é o Application Controller. E eu tenho aqui um outro componente que é o DEX. O DEX é um componente para gerar a autenticação com elementos externos.

**[03:34]** Por exemplo, OpenID, o IDC, o LDAP e por aí vai. Então o DEX é mais utilizado para autenticação. Esses caras aqui é que vão fazer realmente o trabalho do Argo CD. Quer dizer que ele é menos importante? Não, mas ele é específico para autenticação. Então, eu tenho o API server que vai fazer a comunicação, eu tenho o repository server que vai pegar as informações do repositório e armazenar para mim, fazer a transformação e armazenar para mim, eu tenho o Redis que vai fazer o cache dessas informações do repositório e eu tenho o application controller que vai realmente aplicar esses manifestos no meu ambiente.

**[04:24]** Entendido então aqui a arquitetura, vamos ver como fazer a instalação desses componentes aqui no meu cluster Kubernetes.

---

← [Introdução ao ArgoCD](../m02-introducao-argocd/dp18-m02-a02-introducao-ao-argocd.md) · [Instalação do ArgoCD - Manifestos](../m02-introducao-argocd/dp18-m02-a04-instalacao-do-argocd-manifestos.md) →
