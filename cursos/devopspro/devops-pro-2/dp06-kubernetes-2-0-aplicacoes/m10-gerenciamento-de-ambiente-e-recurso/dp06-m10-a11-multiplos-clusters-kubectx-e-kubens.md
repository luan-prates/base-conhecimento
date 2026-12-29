---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Gerenciamento de Ambiente e Recurso"
aula: 11
titulo: "Múltiplos Clusters - kubectx e kubens"
duracao: "05:17"
status: transcrita
conteudo_id: 736
video_id: "f7ccbf99-c6c6-4b98-9d5a-cc0bd062d31d"
temas: []
---

# Múltiplos Clusters - kubectx e kubens

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Gerenciamento de Ambiente e Recurso](dp06-m10-gerenciamento-de-ambiente-e-recurso.md)

← [Múltiplos Clusters - kubectl config](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a10-multiplos-clusters-kubectl-config.md) · [Resources - Introdução](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a12-resources-introducao.md) →

## Conteúdo

Link para o kubectx:
 https://kubectx.dev/

## Transcrição

**[00:00]** Bom, então agora chegou a hora de você entender como fazer a sua troca de contexto em namespace de uma forma muito mais simples, sem utilizar o kubectl config. Para isso, você vai precisar de duas ferramentas, que são o kubectx e o kubenspace. O kubectx vai te ajudar na hora de gerenciar os seus contextos e o kubens, o namespace. Eu vou abrir aqui o site do projeto. Na verdade, no projeto aqui, o repositório é o kubectx e aqui você vai ter os dois, tanto o kubectx quanto o kubens. O link desse projeto vai estar aí embaixo na plataforma, mas aqui, se você botar kubectx.dev, ele já vai para o projeto.

**[01:01]** kubectx.dev, ele vai lá e te redireciona aqui para o projeto sem problema nenhum, certo? Bom, para fazer a instalação aqui é muito simples, você fazer aqui é através de plugin no caso do brio install você vai poder utilizar o chocolatei o apt também ou você pode baixar aqui os binários porque nada mais é o kubectx e o kubens nada mais é do que um projeto escrito em Go. Então, você pode pegar aqui sem problema nenhum, certo? Eu, no caso aqui, já tenho instalado e eu posso executar aqui, ó, kubectx. Ele vai me mostrar, ó, qual é o contexto que eu tenho agora definido e quais que eu tenho, né, nesse momento. No caso aqui, ó, eu tenho o homolog, tem o prod e eu estou utilizando agora o de prod se eu executar aqui agora o kubectl get nodes ele vai estar me mostrando aqui os quatro nós eu estou no contexto de produção agora se eu quiser mudar é molezinha que eu vou fazer aqui eu vou executar o bictx pegar aqui o nome do meu contexto eu acabei de listar e eu mudo aqui o contexto e agora o bictl getnodes ele vai lá e mostra para mim então é muito mais fácil de mudar de um contexto para o outro né e também de instar os contextos para saber qual que eu vou utilizar. Agora, vamos imaginar o seguinte, eu estou trabalhando homologação e produção, agora eu estou em homologação, quero mudar para produção, eu posso executar o kubectx, colocar o nome lá de produção e ele vai mudar de volta para o contexto que eu estava utilizando.

**[02:42]** Mas como eu estava nele anteriormente, antes de mudar para homolog, eu posso executar simplesmente kubectx, passar um traço aqui e ele volta lá para o meu contexto de produção. Então sempre que eu executo esse comando aqui, kubectx com um traço, ele volta para o meu contexto anterior. Pois, se eu quiser mudar para homologação, executo aqui de novo ele vai lá e muda para homolog então ajuda muito na hora de gerenciar e mudar os meus contextos o kubectx e o kubens se eu vir aqui kubens ele vai mostrar os namespaces que eu tenho nesse meu contexto atual inclusive ele me mostra eu tô trabalhando agora com o app ABC mas digamos que eu queira mudar agora para o kubisystem mudar aqui para o contexto do kubisystem ele já mudou o contexto se eu vir aqui agora kubectl get deploy, não vai ter nada, ou melhor, tem aqui o do kubesystem porque eu mudei pro namespace que tem lá todos os processos, todos os objetos do sistema do kubernetes, eu fiquei na cabeça que eu fui pro default, não sei porque mas agora vamos pro default, eu vou mudar aqui, do kubesystem eu vou pro default e aí ele vai alterar pra mim, e agora se eu vir aqui com kubectl deploy o que vai acontecer?

**[04:15]** não tem nada, e eu posso também voltar da mesma forma kubens traço, ele vai voltar lá pro kubectl e aí eu consigo na executar aqui e visualizar o depósito então essas duas ferramentas vão te dar muito mais produtividade na hora de você trabalhar gerenciando seus contextos gerenciando os múltiplos clusters Kubernetes. Então, já pega, coloca eles aí, porque, cara, com eles você vai ganhar produtividade e sendo mais produtivo, mais produtiva, você vai se diferenciar no mercado. Você não vai perder tempo ali com troca de contexto e também não vai ficar dependente do VS Code, que também ajuda muito aqui, na hora de fazer a troca de contexto, mas cara, é importante você saber fazer via linha de comando.

**[05:07]** Então, aprende como fazer no VS Code, como fazer com o kubiconfig e como ter mais atividade utilizando o kubectx e o kubens.

---

← [Múltiplos Clusters - kubectl config](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a10-multiplos-clusters-kubectl-config.md) · [Resources - Introdução](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a12-resources-introducao.md) →
