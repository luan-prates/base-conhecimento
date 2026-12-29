---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Primeiros passos"
aula: 18
titulo: "Comandos importantes"
duracao: "07:06"
status: transcrita
conteudo_id: 655
video_id: "bb1dce5f-9339-48e5-a17f-4bff2b2160b3"
temas: []
---

# Comandos importantes

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Primeiros passos](dp06-m03-primeiros-passos.md)

← [Endpoint - Endpoint Slice](../m03-primeiros-passos/dp06-m03-a17-endpoint-endpoint-slice.md) · [Introdução](../m04-primeira-aplicacao/dp06-m04-a01-introducao.md) →

## Transcrição

**[00:00]** Então antes da gente encerrar aqui esse capítulo, vamos revisar aqui alguns comandos importantes que a gente viu aqui conforme foi entendendo os elementos do Cluster Kubernetes. O primeiro deles é o kubectl get, onde você consegue listar qualquer objeto do Kubernetes. Você pode listar aqui os nós do Cluster Kubernetes, você pode listar aqui os pods do Cluster Kubernetes, você pode listar aqui os pods do cluster kubernetes, você pode listar aqui os deployments também, os repcassets e por aí vai. Você tem também a opção de verificar em mais detalhes utilizando o "-o wide", onde dá mais detalhes aqui sobre a listagem você consegue também além do menos o ai você consegue retornar aqui o objeto em formato e é bom então é muito legal quando você não tem ali mais um manifesto do objeto rodando no curso da kubernetes você consegue por exemplo pegar aqui ó executar aqui com o ctr get deploy e aí eu vou colocar aqui meu deploy certo aqui no caso deixa eu pegar aqui acho que é meu deployment né ah não no caso foi o web mas eu consigo pegar aqui ó deploy web consigo listar e se eu pegar aqui ó menos o yaml eu consigo ter em formato yaml e eu consigo pegar aqui o meu arquivo, botar aqui ó, web.yaml, eu tenho aqui ó, um output, a mesma estrutura de yaml que eu utilizei, é claro, tem aqui alguns campos que o Kubernetes preenche, mas você já tem aqui uma base para você recuperar o seu arquivo, certo?

**[01:49]** uma base para você recuperar o seu arquivo certo então no kubectl ele tem esses recursos eu tenho também o kubectl describe que vai ser utilizado para você pegar ali mais informações sobre um objeto e aí mesma coisa eu tenho o describe para nodo kubernetes eu tenho aqui para pod para replica set e por aí vai é importante você sempre colocar depois do describe o tipo de objeto que você quer a informação e também o nome. Se você colocar o nome, ele vai retornar aqui só esse cara. Ele vai retornar só o objeto que você colocou. Agora, se você coloca aqui deploy apenas, o tipo do objeto, vai retornar todos que tem aí disponíveis é claro aqui no caso só tem um ele vai retornar só web mas eu posso colocar aqui também ó pode ele vai retornar ao todos os podes que eu tenho nesse momento ele vai trazer aqui no caso na todas as réplicas aqui da minha aplicação normalmente você vai colocar o nome que você tá procurando algo específico certo depois eu tenho também o clube CTL porte por hoje né que faz o redirecionamento na do meu da minha porta local para porta do meu pode ou eu posso fazer também para porta do meu serviço se eu colocar aqui ó é forte ford service e botar aqui web acho que o web colo é web aqui foi web colo se eu colocar aqui web colo e ao invés de utilizar 30 mil botar a 80 80 com a porta 80 do meu serviço a ele funciona também tá então você pode utilizar o port forward tanto pra pod ou também pra service esse cara você vai utilizar bastante para verificar

**[03:32]** conectividade verificar se um pod está rodando e esse cara que é bastante importante então port forward vai te e em diversos cenários além disso eu tenho também o clube ctr blogs com o clube ctr logo eu consigo ver o output do meu pode eu consigo ver e os registros de log do meu pode então por exemplo se eu ver aqui o clube ctr get pode e pegar aqui um desses pode aqui executar cubctl-logs eu consigo ver na a saída consigo ver as informações aí do meu pode também te ajuda bastante na hora de resolver problemas e eu tenho também o cubctl exec que me permite executar um comando dentro do meu pod. Então, se eu vir aqui, ó, kubectl exec, colocar aqui o meu pod, o nome do meu pod, e executar aqui o comando ls, ele vai, ó, listar aqui os arquivos de diretórios no diretório corrente do meu pod.

**[04:39]** Ou eu posso também vir aqui, executar o kubectl exec, menos it, colocar aqui o nome do meu pod, ou fazer aqui, colocar aqui também é isso mesmo, menos it, colocar aqui e definir opa, definir aqui barra bin barra bash e aí, o que vai acontecer? eu vou entrar em modo interativo e eu consigo interagir aqui com o terminal. Eu posso verificar se está tendo algum problema, posso fazer teste de conexão com outro pod. Enfim, ajuda bastante também na hora de resolver problemas. E o último comando aqui é o que a gente utilizou lá para testar a conexão com o meu service cluster IP, utilizou lá para testar a conexão com o meu service cluster IP, que é o kubectl run, onde eu consigo rodar aqui um pod, um naked pod, e consigo fazer testes também dentro do meu cluster.

**[05:38]** Coloco aqui kubectl run, dou o nome do meu pod, posso adicionar aqui o rm para ele remover assim que eu encerro aqui o uso do pod, e eu posso colocar aqui a imagem que vai ser utilizada, por exemplo, posso colocar aqui o index da vida, defino se vai ter aqui o "-it", para entrar em modo interativo normalmente você vai fazer e aqui eu coloco a barra bin barra bash para utilizar aqui um comando específico ele vai fazer a criação vai liberar aqui o terminal e eu consigo trabalhar aqui com o meu pod no caso eu vou ter um naked pod, se eu vir aqui agora, abrir o terminal, kubectl, get pod, cadê, tá aqui, cadê, ele tá aqui em cima, tá ele aqui, ó, tá ele aqui rodando, eu no caso aqui não coloquei o rm, se eu vir aqui e botar um exit, ele vai parar aqui, né, no caso, no caso aí não vai parar porque na verdade eu utilizei ali o end next então ele vai continuar rodando mas aí no caso eu não quero mais utilizar esse cara só vem aqui o ctr delete pod e tá tudo certo aí vai deletar e aí beleza certo então esses comandos é bom você sempre revisar testar verificar que vão te ajudar bastante no seu dia a dia

---

← [Endpoint - Endpoint Slice](../m03-primeiros-passos/dp06-m03-a17-endpoint-endpoint-slice.md) · [Introdução](../m04-primeira-aplicacao/dp06-m04-a01-introducao.md) →
