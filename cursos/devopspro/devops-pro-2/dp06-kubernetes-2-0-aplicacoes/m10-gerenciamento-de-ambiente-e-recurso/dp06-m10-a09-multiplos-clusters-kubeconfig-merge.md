---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Gerenciamento de Ambiente e Recurso"
aula: 9
titulo: "Múltiplos Clusters - Kubeconfig Merge"
duracao: "04:09"
status: transcrita
conteudo_id: 734
video_id: "d74e0118-1c25-402f-96e5-beadd68b843e"
temas: []
---

# Múltiplos Clusters - Kubeconfig Merge

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Gerenciamento de Ambiente e Recurso](dp06-m10-gerenciamento-de-ambiente-e-recurso.md)

← [Múltiplos Clusters - Escolhendo o KubeConfig](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a08-multiplos-clusters-escolhendo-o-kubeconfig.md) · [Múltiplos Clusters - kubectl config](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a10-multiplos-clusters-kubectl-config.md) →

## Transcrição

**[00:00]** Então vamos lá, vamos entender aqui como juntar esses dois arquivos. É importante você entender também que além de passar o parâmetro kubiconfig no comando do kubectl, eu tenho também a variável de ambiente kubiconfig. Essa variável você pode especificar arquivos que você vai utilizar ali no kubectl. Por padrão, quando você não define ele, ele vai lá no .kubectl.config. Mas se eu, por exemplo, executar aqui utilizando a variável kubectl.config e passar aqui o barra aula e definir aqui também o meu arquivo, eu posso executar o kubectl get nodes e aí ele vai trabalhar com justamente esse arquivo aqui e aí você pode colocar no export vários arquivos e tudo mais eu não gosto muito de trabalhar dessa forma deixo sempre lá o diretório padrão porque eu utilizo em diversos lugares o meu kubectl então eu não gosto muito de mudar a configuração padrão só se realmente for necessário mas para fazer o merge aqui dos meus dois arquivos eu posso fazer o seguinte eu posso definir essa variável aqui kubectl config apontando para o meu arquivo aqui prod config colocando aqui dois pontos e definindo o meu outro arquivo também botando aqui o aula k8s homologação ou seja vou trabalhar com esses dois arquivos aqui e aí eu executo o comando kubectl config view passando aqui a flag flatten e esse cara que vai fazer aqui ele vai

**[01:49]** mostrar pra mim a configuração de kubiconfig com o merge desses dois arquivos e aí eu posso fazer o seguinte eu venho aqui e aí eu vou criar um arquivo chamado merge config.yaml. E aí, o que vai acontecer? Eu vou ter aqui o meu arquivo com os dois mergeados. Eu tenho os dois clusters, eu tenho aqui também os dois usuários e eu tenho aqui também os dois contextos. e eu tenho aqui também os dois contextos. Então agora eu posso pegar aqui o terminal, dar um CRE e fazer uma cópia. Pegar aqui esse arquivo que está aqui, aula, merge, config e copiar lá para o meu diretório.

**[02:40]** .kub, config, executo, está lá. Dou um CRE e agora se eu executar aqui, kubectl get nodes, está lá, ele está utilizando agora no caso o ambiente de produção, se eu pegar lá o arquivo, abrir aqui no no VS Code o kubiconfig se eu olhar aqui cadê? aqui ó, meu arquivo de configuração, deixa eu até tirar aqui essa parte aqui do lado aqui ó, o current context ele tá ó, do nyck8sprod que é o contexto de produção se eu pegar aqui o nome de homologação aqui na mão e colocar aqui, ele já vai direto pro de homologação.

**[03:32]** Eu posso fazer aqui também utilizando a extensão do Kubernetes. Se eu pegar aqui a extensão do Kubernetes, ele mostra pra mim os dois clusters. E aí eu posso setar aqui o contexto corrente e ele muda também, vem aqui ele vai mudar para a produção, certo? Então essa é a forma que eu posso fazer o merge e a forma simples que eu posso trabalhar aqui mudando os meus contextos, mas no próximo vídeo eu vou te mostrar como fazer isso via linha de comando utilizando o kubectl.

---

← [Múltiplos Clusters - Escolhendo o KubeConfig](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a08-multiplos-clusters-escolhendo-o-kubeconfig.md) · [Múltiplos Clusters - kubectl config](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a10-multiplos-clusters-kubectl-config.md) →
