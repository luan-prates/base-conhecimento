---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Estratégias de Atualização da sua Aplicação"
aula: 1
titulo: "Introdução"
duracao: "01:44"
status: transcrita
conteudo_id: 841
video_id: "e57058e4-ff42-4825-a36a-1db1dd39e1b6"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Estratégias de Atualização da sua Aplicação](dp06-m16-estrategias-de-atualizacao-da-sua.md)

← [Taint e Tolerations - Padrão do Kubernetes](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a18-taint-e-tolerations-padrao-do-kubernetes.md) · [Montando o Ambiente](../m16-estrategias-de-atualizacao-da-sua/dp06-m16-a02-montando-o-ambiente.md) →

## Transcrição

**[00:00]** Fala aí, beleza? Seja bem-vindo ao nosso capítulo de estratégias de deploy no Kubernetes, porque não é só a questão de executar a sua aplicação no cluster Kubernetes. Muitas vezes, ou melhor, todas as vezes, nós vamos colocar atualizações da nossa aplicação, sair da versão 1 para a versão 2.0, sair da 2 para a 3, e garantir uma troca de versão suave com todos os processos ali bem definidos de forma que você consiga testar utilizar o recurso computacional necessário definido pra esse processo garantir uma boa experiência para o usuário para quem não sinta o impacto dessa atualização vai fazer você se diferenciar como um profissional que sabe trabalhar corretamente com o Kubernetes, com o desenvolvimento de aplicações de grande porte, escaláveis e também com o DevOps. Eu quero que você seja esse profissional. Então, esse capítulo é específico para estratégias de deploy no Kubernetes. Tudo que eu vou mostrar aqui nesse capítulo, eu estou levando em consideração só os recursos do Kubernetes, o que o Kubernetes tem para oferecer para a gente para fazer o deploy de aplicações.

**[01:15]** Então, você vai poder utilizar aqui sem nenhuma outra ferramenta. É claro que dá para implementar com outras ferramentas, podendo ficar mais fácil fazer esse processo e até utilizar outras estratégias. Mas aqui vamos utilizar só o Kubernetes, beleza? Então aqui eu vou falar sobre o Recreate Deployment, o Rampage Deployment, o Blue-Green e o Canary Deployment, certo? Então vamos lá falar sobre estratégias de deploy.

---

← [Taint e Tolerations - Padrão do Kubernetes](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a18-taint-e-tolerations-padrao-do-kubernetes.md) · [Montando o Ambiente](../m16-estrategias-de-atualizacao-da-sua/dp06-m16-a02-montando-o-ambiente.md) →
