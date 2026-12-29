---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Persistência de Dados e Volume"
aula: 1
titulo: "Introdução"
duracao: "02:26"
status: transcrita
conteudo_id: 756
video_id: "34dbbd2d-dfb2-41c0-8628-52228e41d39b"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Persistência de Dados e Volume](dp06-m11-persistencia-de-dados-e-volume.md)

← [Dicas e Boas Práticas](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a24-dicas-e-boas-praticas.md) · [Como funciona volume no Kubernetes](../m11-persistencia-de-dados-e-volume/dp06-m11-a02-como-funciona-volume-no-kubernetes.md) →

## Transcrição

**[00:00]** Fala aí, beleza? Seja bem-vindo a mais um capítulo aqui no nosso curso de Kubernetes Aplicações. Agora a gente vai falar sobre um assunto que é muito importante quando a gente trabalha com o Kubernetes para executar aplicações. E eu posso dizer que é um dos assuntos que a galera que está começando tem mais dificuldade. E isso acaba gerando até alguns mitos quando se vai usar Kubernetes e containers. Falar que não dá para trabalhar com dados persistentes em containers, não dá para trabalhar com armazenamento de informações em containers, que eu só tenho que trabalhar com aplicações stateless, aplicações que não têm estado em containers, porque eu posso perder os meus dados.

**[00:45]** Então, nesse capítulo, o meu objetivo é simplificar o uso de volumes no Kubernetes para que você consiga utilizar sem problema nenhum e que você não carregue esse mito também de que não dá para trabalhar com persistência de dados em containers. Então, esse capítulo é dedicado ao uso de volumes no Kubernetes. Então, cara, como eu disse, é um conteúdo que muita gente tem dificuldade, parece simples, mas realmente tem as suas particularidades. Então, se dedica, assiste com carinho, vai com calma, pratica para que você entenda como funciona volumes no Kubernetes e que você se diferencie como profissional que realmente sabe trabalhar com essas tecnologias.

**[01:34]** Então, nesse capítulo aqui, a gente vai falar sobre como funciona o uso de volumes no Kubernetes, o que é uma aplicação Stateless, o que é uma aplicação stateful, onde você vai utilizar volumes. Os elementos de volumes no Kubernetes, a gente vai falar sobre volume, sobre o persistent volume, sobre o persistent volume claims, sobre o storage class e como utilizar isso dentro do seu pod. E além disso, a gente vai revisitar aqui dois assuntos que a gente já falou, mas agora voltado para volume. Nós vamos falar sobre o Limit Range voltado para volumes e também sobre o Resource Cota no Kubernetes voltado também para volumes. Então, nesse capítulo aqui, você vai sair dominando o uso de volumes no Kubernetes, certo?

**[02:24]** Então, vamos lá falar sobre volumes.

---

← [Dicas e Boas Práticas](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a24-dicas-e-boas-praticas.md) · [Como funciona volume no Kubernetes](../m11-persistencia-de-dados-e-volume/dp06-m11-a02-como-funciona-volume-no-kubernetes.md) →
