---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "Estratégias Avançadas de Implantação"
aula: 2
titulo: "Introdução a AppProjects"
duracao: "02:26"
status: transcrita
conteudo_id: 1120
video_id: "3e6be3c1-14eb-431b-bc8c-d6d4e38692bd"
temas: []
---

# Introdução a AppProjects

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [Estratégias Avançadas de Implantação](dp18-m05-estrategias-avancadas-de-implantacao.md)

← [Introdução](../m05-estrategias-avancadas-de-implantacao/dp18-m05-a01-introducao.md) · [AppProjects Básico](../m05-estrategias-avancadas-de-implantacao/dp18-m05-a03-appprojects-basico.md) →

## Transcrição

**[00:00]** Bom, o primeiro recurso que eu quero mostrar aqui para você é o App Project. O que é o App Project? Até agora, quando a gente criou aqui as nossas applications para gerenciar as nossas aplicações, na hora de definir o projeto, que eu vou mostrar aqui inclusive no manifesto direto, na hora de definir o nosso projeto, o nosso project, nós trabalhamos com o default. E agora eu quero justamente mostrar para você como criar projetos, que são os App Projects, e como eles podem ajudar você a fazer a governança das suas applications. O App Project é um objeto também criado aqui no Argo CD que te dá alguns recursos de governança. Com ele você consegue definir e restringir quais são os repositórios Git que você pode utilizar para as suas applications daquele projeto. Você pode especificar também quais você pode e não pode, na verdade, utilizar em relação ao repositório Git.

**[01:10]** Você pode também definir qual namespace você vai utilizar, qual cluster Kubernetes você vai utilizar, se você estiver trabalhando com múltiplos clusters Kubernetes. Você pode também limitar quais são os tipos de objeto que uma application pode criar e não pode criar, criando whitelists e blacklists. Além disso, você pode definir as janelas de atualização, qual período do dia ou quais períodos do dia eu posso fazer a atualização da minha aplicação caso tenha sido alterado lá no repositório Git. Então, basicamente, o AppProje, além de ajudar você a categorizar as suas applications, separar as suas aplicações por projetos, você consegue ter essas governanças, você consegue fazer uma gestão muito mais refinada das suas applications certo é um recurso avançado e que poucos profissionais utilizam e faz toda a diferença na hora de você organizar o isso as suas aplicações e os seus projetos com o Argo CD então agora no próximo vídeo vamos começar a ver na prática como isso funciona

---

← [Introdução](../m05-estrategias-avancadas-de-implantacao/dp18-m05-a01-introducao.md) · [AppProjects Básico](../m05-estrategias-avancadas-de-implantacao/dp18-m05-a03-appprojects-basico.md) →
