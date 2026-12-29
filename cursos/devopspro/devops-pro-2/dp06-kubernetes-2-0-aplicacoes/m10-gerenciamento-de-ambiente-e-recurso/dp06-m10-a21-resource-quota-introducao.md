---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Gerenciamento de Ambiente e Recurso"
aula: 21
titulo: "Resource Quota - Introdução"
duracao: "04:33"
status: transcrita
conteudo_id: 752
video_id: "49424345-8559-4b26-8fd2-43a05c9459a3"
temas: []
---

# Resource Quota - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Gerenciamento de Ambiente e Recurso](dp06-m10-gerenciamento-de-ambiente-e-recurso.md)

← [Limit Range - Definir valores mínimos e máximos](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a20-limit-range-definir-valores-minimos-e-maximos.md) · [Resource Quota - Limitando Recursos](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a22-resource-quota-limitando-recursos.md) →

## Transcrição

**[00:00]** Show de bola! Então agora você já está entendendo mais sobre gerenciamento de recursos no Kubernetes, como definir recurso computacional para os seus containers ali na definição do seu pod, como você criar regras para validar se pode ser utilizada aquela quantidade toda de recurso ou não no seu pod, mas a gente viu tudo aqui a nível de pod E quando a gente fala sobre gerenciamento de ambientes com o Kubernetes Eu não vou trabalhar somente com o pod Porque dentro do meu cluster Kubernetes eu tenho diversos pods Eu posso criar ali vários isolamentos no meu cluster Kubernetes Para rodar as minhas soluções utilizando o que? Utilizando o namespace.

**[00:56]** Então, agora, eu quero te mostrar aqui o Rissan Cicota. O Rissan Cicota, ele faz também o gerenciamento de recurso dos seus pods no Cluster Kubernetes, mas ele faz esse gerenciamento a nível de namespace, ou seja, você limita o recurso computacional que vai ser utilizado a nível de namespace. Quanto que os pods que vão estar naquele namespace podem utilizar no total. Isso é fantástico, por quê? Você consegue, utilizando o namespace, separar os seus ambientes de homologação, de produção, caso você esteja utilizando só um cluster Kubernetes Ou criar vários namespaces para cada projeto, para cada equipe, para cada squad E limitar o recurso computacional para cada um desses namespaces E aí com isso você consegue gerenciar muito melhor o recurso computacional do seu ambiente Kubernetes.

**[01:49]** Você consegue definir que homologação vai ter ali menos recurso do que produção, caso você esteja utilizando ali só um cluster Kubernetes para os dois ambientes. Você consegue limitar cada recurso computacional que vai ser utilizado para cada projeto, para cada squad, e você consegue gerenciar muito melhor o seu ambiente. Então, você vai utilizar o resource quota toda vez que você quiser limitar recurso a nível de namespace. O limit range você vai utilizar para definir valor padrão para os pods em relação a recurso, definir o mínimo e o máximo a nível de pod ou de container, e o resource quota você vai fazer isso a nível de namespace.

**[02:35]** Então, você vai sempre utilizar limit range e resource quota em conjunto. E o que você pode limitar em relação a recurso computacional com riscos cota você pode limitar o limite máximo no limite de cpu e memória o total que vai ser utilizado como resource limit para cpu e memória e você pode também é definir o valor máximo que vai ser utilizado em relação a request também então a soma que vai ser utilizado ali em relação a request também. Então, a soma que vai ser utilizada ali no request. E com isso, você consegue fazer a limitação de recurso de CPU e de memória. Mas não é só isso. Você consegue estender recursos, ou seja, você consegue definir também recursos que não estão ali com padrão como por exemplo o gpu tá quando a gente fala hoje é em ambiente de desenvolvimento ambiente computacional muitas vezes a gente trabalha ele também com machine learning que utiliza gpu então você consegue estender esse comportamento também para limitar recursos de GPU, caso você esteja utilizando esse tipo de processamento também.

**[03:51]** Fora isso, você consegue limitar recursos de histórias, que a gente vai ver daqui a pouco quando a gente falar sobre volume, e você consegue também criar cotas de quantidade de recursos. Ao invés de você colocar lá, ah, eu vou limitar CPU e memória. Não, você pode limitar a quantidade de pods que vai ter ali dentro daquele namespace, quantidade de deployments, de services, de stateful sets, que a gente vai ver mais na frente. Então, você consegue limitar recursos no seu namespace com resource quota a nível de recurso computacional ou de quantidade de objetos. E a gente vai ver cada um desses caras agora.

---

← [Limit Range - Definir valores mínimos e máximos](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a20-limit-range-definir-valores-minimos-e-maximos.md) · [Resource Quota - Limitando Recursos](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a22-resource-quota-limitando-recursos.md) →
