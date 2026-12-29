---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "Blue-Green e Canary Deployments com Argo Rollouts"
aula: 8
titulo: "Analysis"
duracao: "04:33"
status: transcrita
conteudo_id: 1153
video_id: "04b1eaee-d83a-43ae-9122-0e2524a28bda"
temas: []
---

# Analysis

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [Blue-Green e Canary Deployments com Argo Rollouts](dp18-m10-blue-green-e-canary-deployments-com.md)

← [Canary Deployment no ArgoCD](../m10-blue-green-e-canary-deployments-com/dp18-m10-a07-canary-deployment-no-argocd.md) · [Canary Deployment com Analysis](../m10-blue-green-e-canary-deployments-com/dp18-m10-a09-canary-deployment-com-analysis.md) →

## Transcrição

**[00:00]** Muito maneiro esse recurso do Argo Rollout, onde você consegue gerenciar as estratégias de deploy para poder fazer a troca de versão sem gerar impacto para o usuário, utilizando o Blue Green, utilizando o Canary e por aí vai. Mas tem um ponto muito importante. O que a gente fez até agora foi um processo que é um semi-automático, vamos dizer assim, porque eu tenho ali o rollout, eu tenho ali como chavear esse deploy, fazer essa mudança de versão, mas tem um ponto muito importante, o processo de chaveamento, de promoção dessa nova versão, meio que foi um manual ali, executando o promote ou utilizando ali um timer para poder fazer essa troca.

**[00:51]** E todo o teste, toda a validação para saber se eu posso ou não fazer essa troca, tem que ser feita por mim e de outra forma, utilizando ali uma outra forma de consultar as métricas e validar a minha aplicação. Mas o Argo Rollout tem um recurso que é fantástico, que é o Analyzer. O que é esse Analyzer? O Analyzer são regras que você pode definir para analisar o comportamento da sua aplicação, dessa nova versão. E caso tudo esteja correto, seguindo uma regra que você define, você pode promover automaticamente a aplicação.

**[01:37]** O Analyzer vai dar um OK e o Argo Rollout vai lá e vai promover. E caso dê ruim, ele vai lá e faz um rollback. E aí isso faz com que o nível de entrega seja ainda mais eficiente, porque você não vai ter que fazer um processo utilizando algo externo, criar um script externo, utilizar uma outra automação junto. O próprio Argo Rollout junto com o Analyzer vai fazer tudo isso para você. E aí você ganha muito mais eficiência. E como é que você pode utilizar o Analyzer? Aqui eu vou mostrar para você a documentação que fala justamente sobre o Analyzer. Deixa eu abrir aqui para a gente. Está aqui já. Aqui, esse cara aqui, esse recurso, ele tem alguns componentes, ele é um CRD e basicamente o que a gente vai ver aqui é o Analyze Template, onde você define um template especificando o que é uma chamada de sucesso, o que gera uma aprovação para o seu processo de mudança.

**[02:48]** E aí, baseado nesse template, você pode vincular ao Argo Rollout que você está utilizando e ele vai utilizar esse template para garantir o sucesso da mudança da sua aplicação. Você pode utilizar vários templates no mesmo rollout e você pode também utilizar o mesmo template em vários outros rollouts. E aí você aumenta o reaproveitamento da sua configuração. Mas o que você pode utilizar aqui como analise, você pode utilizar aqui diversas ferramentas integradas. Então aqui você consegue ver, deixa eu atualizar aqui porque não está fazendo o scroll aqui do lado.

**[03:34]** Opa, vamos ver aqui. Agora acho que foi. Aqui você pode utilizar diversas ferramentas. Você pode utilizar o Prometheus, você pode utilizar o prometeu os você pode utilizar o data dog você pode utilizar o new reiki Wave front você pode criar um job para poder fazer essa análise caso você não tem aqui uma integração então você tem aqui vários recursos que vão te ajudar aqui a verificar o comportamento dessa nova versão verificar o comportamento da sua aplicação, antes de você fazer todo o processo de mudança. Te dando muito mais confiabilidade e automação nesse processo. Então, vamos lá. Vamos implementar aqui o Analyzer.

**[04:20]** E aqui a gente vai trabalhar com o Prometheus. E aí, vamos fazer aqui a criação, vendo na prática, e automatizar aqui todo o nosso processo de mudança de versão.

---

← [Canary Deployment no ArgoCD](../m10-blue-green-e-canary-deployments-com/dp18-m10-a07-canary-deployment-no-argocd.md) · [Canary Deployment com Analysis](../m10-blue-green-e-canary-deployments-com/dp18-m10-a09-canary-deployment-com-analysis.md) →
