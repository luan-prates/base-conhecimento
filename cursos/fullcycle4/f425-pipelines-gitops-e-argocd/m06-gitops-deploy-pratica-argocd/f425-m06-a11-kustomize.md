---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Pipelines, GitOps e ArgoCD"
modulo: "GitOps Deploy Prática ArgoCD"
aula: 11
titulo: "Kustomize"
duracao: "05:11"
status: transcrita
conteudo_id: 18970
video_id: "55f32af5-e165-48db-aae1-4d7ffaed05f6"
temas: []
---

# Kustomize

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Pipelines, GitOps e ArgoCD](../f425-pipelines-gitops-e-argocd.md) › [GitOps Deploy Prática ArgoCD](f425-m06-gitops-deploy-pratica-argocd.md)

← [Auto Prune](../m06-gitops-deploy-pratica-argocd/f425-m06-a10-auto-prune.md) · [Overlay](../m06-gitops-deploy-pratica-argocd/f425-m06-a12-overlay.md) →

## Transcrição

**[00:00]** Bom, até aqui tudo que a gente fez funciona super bem, a gente já sabe fazer o deploy, a gente já sabe deixar o nosso deploy automatizado, o nosso ambiente sempre trazendo para ele ficar sempre estável, mas chega uma hora que isso alcança um limite, geralmente nas nossas produções. nas nossas aplicações corporativas, a gente tem mais de um ambiente rodando. Então a gente tem pelo menos um ambiente de homologação staging e o ambiente produtivo, que é a vida real. Bom, e nesses casos o que acontece? Se a gente tiver que utilizar um arquivo para configurar em cada ambiente, a gente acaba tendo um problema, porque cada ambiente tem uma demanda, tem uma configuração, e se a gente depende de configurar cada um desses, só as coisas que são modificadas, a gente acaba correndo o risco de às vezes colocar configurações de produção que precisavam estar em produção, mas com as configurações de homologação.

**[01:03]** E aí a gente pode errar a capacidade dos nossos recursos, afetando assim a qualidade da nossa aplicação. Bom, e para esses casos, para evitar esses problemas, é que tem o Customize. O Customize é uma ferramenta nativa baseada para gerenciar os Kubernetes. Ou seja, que ela já conversa muito bem com o Argo e ela tem um objetivo simples. Ela cria uma base comum e overlays por ambiente. O que isso quer dizer? Bom, isso quer dizer que ela tem um arquivo base, onde tem todas as configurações que são imutáveis. Então, por exemplo, o nome da aplicação, geralmente a gente utiliza o mesmo em todos os ambientes. Então a gente não precisa ficar alterando isso.

**[01:50]** Então, as informações que não precisam alterar, elas ficam nessa base, que é um valor comum para todos os ambientes. Agora, informações sobre quanto de memória o nosso cluster precisa ter, quantas pods precisam estar rodando, tudo isso a gente vai colocar em cada overlay por cada ambiente. Ou seja, cada overlay só descreve, só muda o que tem no ambiente dele respectivo. Ou seja, a gente não precisa ficar reescrevendo. todo o nosso arquivo, todo o manifesto. A gente só muda aquilo que realmente precisa ser modificado em cada ambiente. A gente só muda as particularidades de cada ambiente. Bom, e outro benefício é que o Argo já entende o Customizer nativamente, porque ele já é baseado em Kubernetes. Então, é uma ferramenta que já roda nele. Bom, e essa configuração já vem embutida dentro do nosso Argo CD.

**[02:48]** Então, ele já roda nativamente. Dentro da nossa ferramenta. E a estrutura do nosso Customize. Ela modifica um pouquinho. Como está lá os nossos arquivos de configuração. A gente agora. Em vez de ter direto lá a nossa pasta Manifest. A gente vai criar mais dois diretórios. Um diretório. É o diretório base. Nesse diretório. A gente vai ter os principais arquivos. Ou os arquivos originais. Ou como o nome da pasta já fala. Os arquivos base. Bom, e aqui está a estrutura do nosso arquivo Customize, né? Então, como que ele vai ser? Bom, a gente vai criar um diretório dentro do nosso pacote Manifest, que vai se chamar Base. Dentro desse arquivo, a gente vai ter o Deployment e o Service.

**[03:36]** E dentro dele, um novo arquivo também, que chama Customization. Aqui, no Deployment e no Service, eles vão ter as principais configurações do nosso ambiente. Ou seja, tudo aquilo que é comum vai estar dentro deles. Tudo aquilo que não precisa mudar, eles são realmente a base de tudo aquilo que a gente precisa de configuração para o nosso cluster. E nesses nossos arquivos, Deployment e Service, e nesses nossos arquivos, Deployment e Service, eles não têm nada de diferente. Eles têm a parte comum de toda a nossa estrutura. Eles não têm nada específico por ambiente. Mas aí, para essas customizações, para essas particularidades por ambiente, entra o nosso novo arquivo, que é o Customization.

**[04:29]** Aqui nesse nosso arquivo, é ele que é o coração para gerenciar os diferentes ambientes que a gente vai configurar. E nesse arquivo Customization, ele tem uma propriedade que chama Resources. Dentro dela, a gente vai referenciar o nosso Deployment e o nosso Service. Ou seja, ele é como se fosse um índice para saber tudo aquilo que ele vai ter de manifesto para aplicar nos ambientes. Depois a gente vai criar uma outra pasta, no mesmo nível de Base, que se chama Overlays. Essa Overlays vai ter uma subpasta para cada ambiente. Aqui para o nosso exemplo a gente só vai usar dois, que é o staging e o production.

---

← [Auto Prune](../m06-gitops-deploy-pratica-argocd/f425-m06-a10-auto-prune.md) · [Overlay](../m06-gitops-deploy-pratica-argocd/f425-m06-a12-overlay.md) →
