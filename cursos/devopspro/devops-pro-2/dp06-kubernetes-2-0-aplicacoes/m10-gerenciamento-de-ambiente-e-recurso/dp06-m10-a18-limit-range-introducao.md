---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Gerenciamento de Ambiente e Recurso"
aula: 18
titulo: "Limit Range - Introdução"
duracao: "03:51"
status: transcrita
conteudo_id: 743
video_id: "a19043e4-8a6a-4f21-8091-25399ee9af9a"
temas: []
---

# Limit Range - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Gerenciamento de Ambiente e Recurso](dp06-m10-gerenciamento-de-ambiente-e-recurso.md)

← [QoS - Quality of Service](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a17-qos-quality-of-service.md) · [Limit Range - Definindo valor padrão](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a19-limit-range-definindo-valor-padrao.md) →

## Transcrição

**[00:00]** Bom, você entendeu então a importância do resource request e do resource limit. Mas como é que você vai fazer para garantir que os pods estão com o resource request limit definido? E pior, como é que você faz para garantir que os valores que estão sendo definidos não estão ali muito exagerados? Uma quantidade muito grande de resource limit ou de resource request. Eu tenho vários objetos no Cluster Kubernetes para me ajudar nessa gestão de recursos. E o principal aqui que eu quero falar com você nesse momento é o limit range. O limit range é um objeto no Cluster Kubernetes onde você consegue limitar as políticas de recurso dentro do seu Cluster Kubernetes.

**[00:49]** Você consegue limitar valores padrões, você consegue colocar valores mínimos e máximos para um recurso computacional, não só para um recurso computacional, mas também para o volume, que a gente vai ver mais na frente. Então, você consegue especificar diversos valores e regras de validação para os seus pods. Mas como é que isso funciona? Como é que eu consigo fazer essa garantia? Toda vez que eu vou executar a criação de um objeto no cluster kubernetes eu tenho três passos que acontecem ali antes de eu aplicar esse objeto o primeiro passo é o processo de autenticação é ver quem é a pessoa que tá solicitando na essa criação de recursos de quem é o usuário e tudo mais depois da autenticação depois que passa por esse processo de saber quem é eu vou verificar a autorização eu vou verificar se essa pessoa que está fazendo aqui a operação ela tem permissão de fazer essa aplicação essa criação de um objeto e o último passo é o processo de admissão eu vou validar se as configurações que estão sendo solicitadas elas são válidas é aqui que que entra o Limit Range. O Limit Range, ele é um Admission Controller.

**[02:29]** Ele é um controlador de admissão. Ele vai fazer com que você consiga garantir essas configurações e não só isso. Você consegue fazer alterações no POS, caso ele não tenha a definição de request nem de limite então como eu disse o que que eu consigo fazer com o limite range eu consigo definir os valores os recursos de fogo de um pode ou de um container ou melhor o valor padrão de um container, eu consigo definir os recursos mínimos e máximos de container ou de pod e eu também consigo fazer essa definição de volume. Então, o o ele entra como um de validação, porque ele vai validar se os valores eh tão realmente válidos e também de mutação, porque caso eu não tenha os valores definidos, ele vai lá e insere como padrão.

**[03:32]** Então, vamos ver alguns exemplos aqui do que eu posso fazer com o Limit Range. Vamos ver aqui tudo que a gente pode fazer. Eu só não vou mostrar agora o Limit Range em relação ao volume, porque a gente ainda não viu o volume. Eu vou voltar lá no Limit Range de volume quando a gente for falar sobre o volume, certo?

---

← [QoS - Quality of Service](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a17-qos-quality-of-service.md) · [Limit Range - Definindo valor padrão](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a19-limit-range-definindo-valor-padrao.md) →
