---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Gerenciamento de Ambiente e Recurso"
aula: 12
titulo: "Resources - Introdução"
duracao: "03:32"
status: transcrita
conteudo_id: 737
video_id: "9c65438a-a5b3-4f70-acb1-189837008f95"
temas: []
---

# Resources - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Gerenciamento de Ambiente e Recurso](dp06-m10-gerenciamento-de-ambiente-e-recurso.md)

← [Múltiplos Clusters - kubectx e kubens](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a11-multiplos-clusters-kubectx-e-kubens.md) · [Resources - Metrics Server](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a13-resources-metrics-server.md) →

## Transcrição

**[00:00]** Bom, então agora a gente vai falar sobre um outro elemento muito importante quando a gente quer trabalhar de forma eficiente no Kubernetes, executar as nossas aplicações de forma escalável, mas também sem comprometer outras aplicações e o nosso ambiente como um todo. A gente vai falar sobre definição de recurso computacional nas nossas aplicações. Basicamente, nós vamos falar sobre gerenciamento de CPU e memória nas nossas aplicações e no ambiente Kubernetes. Eu já falei sobre isso também no curso de Docker. O que acontece muito nos nossos ambientes quando a gente está executando uma aplicação? Seja por qualquer problema, por questões de bug da nossa aplicação ou até o código não está performando na maneira correta por conta de um algoritmo mal implementado, ou mesmo porque você está recebendo um número elevado de requisições naquele momento.

**[00:56]** Pode acontecer da nossa aplicação consumir um número elevado e além do esperado de CPU ou de memória. E quando a gente não consegue limitar o consumo de CPU e memória de uma aplicação no ambiente Kubernetes, isso pode comprometer todo o nosso ambiente e outras aplicações, porque eu posso ter a minha aplicação consumindo todo o recurso computacional daquele nó que está sendo executado no cluster Kubernetes. E aí, as aplicações que estão sendo executadas junto com ela no mesmo nó, vão passar por problemas em relação ao consumo de recurso, vai faltar CPU, vai faltar memória para as outras aplicações.

**[01:45]** Isso pode comprometer as nossas soluções como um todo. Então, quando a gente trabalha não só com o Docker, mas com o Kubernetes, é uma boa prática você definir limitações de recurso computacional para a sua aplicação, para o seu processo que está sendo executado. Mas no Kubernetes, a gente não fala só em limitar recurso computacional, limitar CPU, limitar memória. A gente fala também em garantir uma quantidade mínima de recurso, ou seja, garantir que a sua aplicação vai ter ali o que é necessário de CPU e memória para funcionar corretamente. Então, quando a gente trabalha com Kubernetes, eu tenho limitação de CPU e memória, mas eu também tenho requisição mínima, ou seja, garantir que eu tenho o mínimo para executar a minha aplicação.

**[02:40]** E quando você define a requisição mínima e o limite máximo de consumo de CPU e memória, você consegue não só executar a sua aplicação de maneira correta, mas proteger todo o ambiente, garantindo que a aplicação não vai consumir além do que é esperado dela. Ah, mas aí, putz, eu estou tendo um consumo acima da média. Aí você tem que analisar se vale a pena aumentar o número de refs para garantir que as requisições vão ser processadas ou analisar o seu código para ver se você não está tendo algum problema. Então, eu vou sempre definir request e limite nas nossas aplicações. E nós vamos fazer isso com CPU e com memória.

**[03:26]** Certo? Então, agora a gente vai falar justamente sobre como fazer isso no Kubernetes.

---

← [Múltiplos Clusters - kubectx e kubens](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a11-multiplos-clusters-kubectx-e-kubens.md) · [Resources - Metrics Server](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a13-resources-metrics-server.md) →
