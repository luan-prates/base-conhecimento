---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "App of Apps Pattern e ApplicationSet"
aula: 4
titulo: "ApplicationSet - Introdução"
duracao: "03:27"
status: transcrita
conteudo_id: 1143
video_id: "10e2a38e-1b3f-4963-9e6b-e7c985c0e433"
temas: []
---

# ApplicationSet - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [App of Apps Pattern e ApplicationSet](dp18-m09-app-of-apps-pattern-e-applicationset.md)

← [Exemplo Prático do App of Apps](../m09-app-of-apps-pattern-e-applicationset/dp18-m09-a03-exemplo-pratico-do-app-of-apps.md) · [ApplicationSet na Prática](../m09-app-of-apps-pattern-e-applicationset/dp18-m09-a05-applicationset-na-pratica.md) →

## Transcrição

**[00:00]** Show de bola, então você aprendeu o App of Apps, mas agora vamos falar sobre o Application Set. O que acontece? Aqui nesse cenário que a gente utilizou o App of Apps, o que eu tive que fazer aqui para fazer o deploy da minha mesma aplicação em diversos ambientes? Eu tive que fazer isso aqui, ter vários arquivos com praticamente um copiar e colar do meu manifesto e emoldar a application, só mudando aqui o nome, mudando aqui o server de destino e aqui no terceiro eu mudei aqui o namespace. E aí com isso, quando eu trabalho com vários ambientes, quando eu trabalho com vários clientes no ambiente multi-tenancy por exemplo é começa a ficar complexa a minha gestão porque eu tenho que ficar copiando e colando eu tenho que mudar só pequenos parâmetros posso acabar fazendo a cópia errada como eu fiz aí alguns vídeos aí atrás e dá algum problema comprometer o meu, e aí dessa forma eu acabo prejudicando a minha gestão e aí, o que que acontece? O app of apps ele não é exatamente pra esse cenário, o que eu falei antes?

**[01:16]** Ele trabalha muito bem com estruturas hierárquicas, onde eu tenho aqui vários microserviços diferentes, que são dependentes ou vários elementos de uma stack, como por exemplo uma stack de observabilidade, onde eu tenho aqui vários microserviços diferentes, que são dependentes, ou vários elementos de uma stack, como por exemplo, uma stack de observabilidade, onde eu tenho Prometheus, Grafana e por aí vai. E aí eu tenho uma application que gerencia tudo. Para cenários como esse, onde eu tenho ali uma repetição do meu deploy e eu só vou mudar alguns parâmetros como Cluster Kubernetes, eu só vou mudar alguns parâmetros como Cluster Kubernetes, Namespace e por aí vai, entra aqui um outro recurso do Argo CD, que é o Application Set. O Application Set é um controlador que você vai declarar um template para a criação da sua application e combinando com parâmetros adicionais, com variáveis que você pode definir como os clusters que fazem parte aqui do Argo CD você pode passar uma lista de parâmetros ele vai pegar esses valores combinar com um template e gerar diversas applications e aí com um manifesto só você consegue fazer deploy em vários ambientes diferentes então se você tem vários clientes com a mesma aplicação se você tem ali uma distribuição de em diferentes regiões faz muito sentido você utilizar o application 7 inclusive você pode combinar aqui os dois eu vou até fazer dessa forma aqui para ficar bem legal e aí você vai ver que a gente consegue criar aqui vários vários applications utilizando só um manifesto eu posso mesmo assim ter o application que vai coordenar esse application set e até outros application set se eu quiser

**[03:03]** então se você tem ele muita repetição você pode utilizar o application set no lugar do app of apps e acabar aqui com esse copy and paste aqui, certo? Você pode pensar até o application set como se fosse um Helm aqui para o Argo CD, porque ele também trabalha ali com templates em Go, certo? Então vamos ver na prática como esse cara realmente funciona.

---

← [Exemplo Prático do App of Apps](../m09-app-of-apps-pattern-e-applicationset/dp18-m09-a03-exemplo-pratico-do-app-of-apps.md) · [ApplicationSet na Prática](../m09-app-of-apps-pattern-e-applicationset/dp18-m09-a05-applicationset-na-pratica.md) →
