---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Mais recursos de Deploy no Kubernetes"
aula: 8
titulo: "Liveness Probes - EXEC"
duracao: "06:21"
status: transcrita
conteudo_id: 711
video_id: "cf664862-7306-46cd-8bec-bfc4b1de5a2d"
temas: []
---

# Liveness Probes - EXEC

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Mais recursos de Deploy no Kubernetes](dp06-m08-mais-recursos-de-deploy-no-kubernetes.md)

← [Liveness Probes - HTTP](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a07-liveness-probes-http.md) · [Liveness Probes - TCP](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a09-liveness-probes-tcp.md) →

## Transcrição

**[00:00]** Bom, vamos entender agora como trabalhar com o Live Nesse Probe, só que agora com o EZEK. O EZEK, ele nada mais é do que a execução de um comando. Se a execução for bem sucedida, a aplicação está saudável. Se for mal sucedida, aí a aplicação pode estar ali não saudável. Certo? Então o que muda é só realmente o modo que ele vai verificar a saúde. O que vai acontecer? Eu vou tirar aqui o HTTP GET, porque eu não vou utilizar esse cara, e eu vou colocar aqui uma outra verificação. Eu coloco aqui o EZEK e, como eu estou executando um comando, eu tenho que especificar aqui o comando que eu vou utilizar. Então, por exemplo, eu vou ver então por exemplo eu vou verificar aqui eu vou executar um cat e verificar se eu tenho aqui né um arquivo específico aqui na minha aplicação vou verificar se eu tenho aqui o arquivo lá health dentro do diretório temp. É claro que aqui eu vou ter que mudar a minha aplicação.

**[01:06]** Eu não vou utilizar aqui o simulador do caos, eu vou colocar aqui uma outra imagem. Eu vou botar aqui registry.k8s.io barra busybox. box certo? vou utilizar aqui essa imagem e eu vou mudar também a inicialização do meu container, eu vou botar aqui no command para ele executar aqui com barra bin barra sh certo? eu passo aqui o menos c opa botar aqui o menos c e aqui eu passo o ardes colocando aqui para executar um touch barra tmp barra health para ir criar o arquivo e aí eu vou fazer o seguinte eu vou dar um sleep aqui de deixa eu ver aqui sei lá é botar 360 segundos certo vou dar um sleep aqui e aí a gente vai fazer um teste, vou colocar aqui 600 segundos logo, vou colocar aqui um slip de 600 segundos e aí vamos fazer o seguinte, vamos rodar esse cara, eu venho aqui, kubectl, apply, "-f", deploy, configurou, kubectl, get pod, é claro que agora a minha aplicação não vai estar funcionando não vai funcionando porque eu agora criei um arquivo já está rodando e se eu verificar

**[02:53]** saúde da minha aplicação está saudável está 13 segundos rodando mas agora eu vou fazer o seguinte eu vou executar aqui o kubectl exec, vou entrar em modo interativo lá dentro do meu pod colocar ele aqui, barra bin barra sh, certo? opa, ah, botei diretório temporário, dou um ls, tem aqui o arquivo health eu vou fazer o seguinte, vou remover esse cara certo, dou um clear e vou sair, agora eu dou um watch, kubectl, opa, cadê aqui?

**[03:47]** Tem que ser rápido, né? Também pra não dar ruim. Opa, deixa eu ver aqui, deu ruim no meu terminal, mas vamos lá, não tem problema não. kubectl, get pod, ah lá, ainda tá rodando, beleza. Vou botar aqui um watch, cadê?o ele agora tá sem arquivo putz na horinha foi lá e restartou agora agora eu consegui na fazer com que ele restartasse porque eu removi o arquivo se eu vir aqui agora deixa eu fechar aqui o terminal né e entrar lá no meu diretório de novo a aula, se eu vir aqui agora e executar o kubectl antes de pegar o get pod de novo, pegarra bin, barra bash. Opa, cadê? O que aconteceu aqui?

**[04:53]** Ele deu um erro de que... Ah, putz, eu botei bash na sh. Agora sim, faz certo da certo na brother, de vez em quando rola essas confusões agora vem aqui, está lá o health de novo, porque ele restartou o container, restaurou e aí beleza, se eu vir aqui, deletar de novo, sair, ele vai perder ali de novo o arquivo vai executar o cat vai ver que deu ruim no arquivo e vai restartar o container de novo deixa só ele terminar agora ele vai dar aquele delay né o period seconds tudo isso vale aqui também na zack então dá um tempo ele vai restartar e o container de novo por conta da falta do arquivo cadê ela já foi e restartou então o comportamento é basicamente o mesmo na univ a idéia é exatamente a mesma eu tenho comando que vai fazer a verificação ali de uma regra que vai determinar se a minha aplicação está saudável caso aquilo não aconteça, ele vai lá e restarta.

**[06:07]** O Initial Delay Seconds, o Period Seconds, o Failure e o Success e o Timeout, tudo isso é levado em consideração nessa configuração do ESEC também. Então agora, vamos ver o TCP.

---

← [Liveness Probes - HTTP](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a07-liveness-probes-http.md) · [Liveness Probes - TCP](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a09-liveness-probes-tcp.md) →
