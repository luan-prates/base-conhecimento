---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Gerenciamento de Ambiente e Recurso"
aula: 10
titulo: "Múltiplos Clusters - kubectl config"
duracao: "08:33"
status: transcrita
conteudo_id: 735
video_id: "740d15a0-c601-4cf1-bc5a-dc8bd331a6ad"
temas: []
---

# Múltiplos Clusters - kubectl config

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Gerenciamento de Ambiente e Recurso](dp06-m10-gerenciamento-de-ambiente-e-recurso.md)

← [Múltiplos Clusters - Kubeconfig Merge](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a09-multiplos-clusters-kubeconfig-merge.md) · [Múltiplos Clusters - kubectx e kubens](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a11-multiplos-clusters-kubectx-e-kubens.md) →

## Transcrição

**[00:00]** Bom, agora que a gente tem o Kubectl já configurado com as duas opções de clusters, os dois contextos configurados, eu posso fazer também essa mudança de um cluster para o outro utilizando o próprio comando do Kubectl. Se você olhar aqui, eu tenho o comando Kubectl config. usando o kubectl config o kubectl config ele justamente me dá diversas opções para configurar aqui o meu acesso às configurações do meu kubectl eu tenho aqui ó como mostrar o meu contexto atual como deletar um contexto como pegar um cluster né como exibir um cluster, setar um cluster, eu tenho como deletar o usuário, tem diversas operações. Adicionar o cluster, remover, eu não curto muito utilizar aqui no Kubectl não, eu prefiro ir lá no arquivo e alterar manualmente, mas é claro que é importante você entender aquela estrutura. Mas, para a mudança de contexto, vale muito a pena você trabalhar aqui com o kubectl config.

**[01:11]** Então, por exemplo, eu tenho aqui o kubectl config. Deixa eu mostrar aqui, o get clusters. Ele vai me mostrar quais são... Opa, botei aqui uma flag na frente, ou melhor, deixei um espaço aqui na frente. Eu tenho aqui o get clusters e ele vai me mostrar os dois clusters. Eu tenho aqui o get users e ele vai me mostrar aqui os usuários. Eu tenho também o get contexts, que ele vai me mostrar os dois contextos. Eu tenho também aqui o kubectl config current context.

**[01:57]** Ele vai me mostrar o contexto atual. Tudo isso você pode ver lá no seu arquivo tranquilamente esse cara aqui é um atalho pela linha de comando e como eu disse pra remover para adicionar eu gosto de fazer manualmente tirando lá do arquivo ou fazendo merge como eu já te mostrei agora pra mudar o meu contexto aí eu utilizo aqui bastante linha de comando que é muito mais fácil do que eu abrir o arquivo e editar pra fazer isso, deixa eu só verificar aqui qual que a gente tá agora deixa eu pegar aqui config get, ou não, current context vamos ver aqui eu tô no de produção então se eu executar aqui agora kubectl get nodes ele vai me mostrar que é o no de produção então se eu executar aqui agora com o bctl getnodes ele vai me mostrar que o ambiente de produção para mudar pro homolog eu posso verificar aqui né o os contextos que eu tenho aí eu utilizo aqui o getcontexts e aí vai me dar aqui os dois nomes, certo? E aqui, deixa eu diminuir aqui um pouquinho, ele até me mostra qual é o corrente aqui também, no get context.

**[03:10]** Então, para mudar, o que eu vou fazer aqui? Eu vou executar kubectl config e vou botar aqui, use context, para definir qual contexto que eu vou utilizar. Aí, no caso, eu copio aqui o nome colo aqui ele vai mudar lá para mim ele mudou o contexto homolog se eu pegar aqui o get context agora o asterisco tá aqui se eu pegar também e botar o o current context ele vai mostrar que homolog e aí eu executando aqui com oubectl get nodes ele vai mostrar para mim os dois nós porque eu tô no ambiente de homologação e um ponto aqui muito interessante também é o seguinte eu posso definir no meu contexto não só o cluster kubernetes que eu vou utilizar mas eu posso definir também qual vai ser o meu name space padrão e aí com isso eu não preciso especificar sempre a flag do name space para executar uma operação por exemplo eu vou executar aqui a criação de um name space aqui no que a gente está agora deixa eu ver aqui por exemplo qual que a gente está a gente tá em uma organização então eu vou vir aqui o kubectl create namespace e aí eu vou botar aqui é app sei lá app abc né que vai ser a aplicação abc que a gente está criando aqui, criei o namespace beleza e aí eu vou fazer aqui um deploy kubectl create deployment meu deploy

**[04:51]** e aí eu vou passar aqui a imagem vou passar aqui a imagem de um nginx mesmo a ideia é só criar o deployment aí beleza, se eu executar aqui kubectl, opa fiz besteira, kubectl get deploy, ainda não passei o namespace Veja lá Deixa eu deletar aqui, ó, Ctl Delete, deploy Vou deletar esse cara E vou executar aqui o comando de criação De novo, só que agora passando aqui O namespace que é O app ABC Vamos lá, beleza Agora sim Se eu pegar aqui ó clubectl get deploy botar aqui ó get deploy ele não vai mostrar aqui o meu deployment só que como eu disse eu agora quero especificar que esse aqui vai ser o meu namespace default vai ser o meu namespace padrão naquele contexto porque cara eu trabalho muito nesse ambiente eu quero não ter que me preocupar em aplicar o parâmetro "-n", e nem colocar definido no meu manifesto. Eu posso fazer isso alterando a configuração do meu contexto, fazendo o seguinte, executando o cubictl, config, E definindo aqui o meu set context.

**[06:27]** Utilizando aqui o meu contexto atual. Pegando aqui o meu corrente. Quando eu boto o current, aqui eu estou definindo que eu vou utilizar o contexto que eu já estou trabalhando aqui nesse momento. E aí eu passo aqui o namespace que eu vou utilizar o contexto que eu já estou trabalhando aqui nesse momento. E aí eu passo aqui o namespace que eu vou utilizar. No caso, é app.abc. Deixa eu ver aqui o que aconteceu. Set context. Botei aqui o keyword. Ah, Name space. Faz certo que dá certo. Olha lá. Ele modificou o meu contexto. Se eu abrir aqui no VS Code o meu barra kubiconfig, vamos ver o que aconteceu aqui.

**[07:19]** Vamos lá. Aqui, olha. O meu contexto de homologação, ele tem esse namespace o app ABC se eu vir aqui agora então Kubectl getnodes tá lá ó ele tá no diretório no meu no meu ambiente de homologação e se eu vir aqui Kubectl get deploy fiz aqui peguei o get nodes, mas agora sim, eu peguei aqui o deploy, ele vai mostrar ali para mim, por padrão, o app abc, eu posso também vir aqui e botar o namespace da mesma forma que eu fiz antes, vai mostrar da mesma forma, mas por padrãorão ele agora vai utilizar o app abc lugar do default então eu consigo fazer isso aqui é utilizando o kubi config mas existem algumas ferramentas que simplificam essa gestão de contexto e namespace.

**[08:27]** E eu vou mostrar para você no próximo vídeo, vai simplificar bastante essa mudança e essa listagem de contexto e de namespace.

---

← [Múltiplos Clusters - Kubeconfig Merge](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a09-multiplos-clusters-kubeconfig-merge.md) · [Múltiplos Clusters - kubectx e kubens](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a11-multiplos-clusters-kubectx-e-kubens.md) →
