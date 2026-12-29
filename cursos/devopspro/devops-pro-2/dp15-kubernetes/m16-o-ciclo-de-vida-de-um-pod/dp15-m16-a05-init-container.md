---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "O Ciclo de Vida de um Pod"
aula: 5
titulo: "Init Container"
duracao: "04:49"
status: transcrita
conteudo_id: 127
video_id: "9abf18b0-6a35-4b66-9abd-51513cb7287a"
temas: []
---

# Init Container

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [O Ciclo de Vida de um Pod](dp15-m16-o-ciclo-de-vida-de-um-pod.md)

← [Init Container](../m16-o-ciclo-de-vida-de-um-pod/dp15-m16-a04-init-container.md) · [Init Container](../m16-o-ciclo-de-vida-de-um-pod/dp15-m16-a06-init-container.md) →

## Transcrição

**[00:00]** Por exemplo aqui do init container, eu vou utilizar o mesmo manifesto que utilizamos no lifecycle. Só que aqui no caso eu vou adicionar o init container. Mas a gente também vai fazer uma mudança ali na aplicação no vídeo seguinte, porque tem como alterar coisas ali. Mas vamos focar aqui primeiro nesse exemplo aqui. Eu venho aqui e coloco fora do containers eu vou colocar aqui ó init containers vou colocar o name vou botar aqui init kubedev io barra ubuntu curl, para fazer aquele curl lá no url vou vir aqui, comand, passar aqui o comand, mesma coisa daqui, vou ver aqui, copiar e vai acontecer ele vai executar o init container que vai inicializar e depois o post start o prestop ele não vai executar e ele me mostra aqui o que executou Aqui, olha Agora, kubectl

**[01:45]** Get pods Olha lá, está inicializando O container de inicialização Vem aqui Olha lá, está inicializando Então ele está executando o curl Já executou e está rodando Se eu for aqui no Pro Olha lá, eu tenho aqui o do start do stop não tenho nada e eu tenho ainda o init container ver aqui ó abrir aqui beleza vou aplicar aqui novamente deixou deletar esse cara eu vou colocar uma url que não existe colocar aqui sei lá teste o que ele vai fazer?

**[02:47]** vamos dar uma olhada foi olha lá gerou erro, por quê? porque não existe essa URL então ele vai ficar ali, tentando inicializar o tempo inteiro e o meu pod não vai ser estartado porque ele não vai dar prosseguimento a inicialização errou e dá uma olhada aqui ó kubectl describe pod cadê? Aqui ó, gerando aqui ó, mais quatro vezes, quatro vezes na verdade, tá vendo? Falhando a inicializar o container. Então, aqui ó, pode inicialize. New weighting. State weighting reason.

**[03:46]** Pode inicialize. Então, ele garante que só saindo com o sucesso da inicialização, ele vai dar prosseguimento à criação do meu pod. Se eu aplicar aqui novamente. Olha lá. Configurou. Dá um get aqui novamente. Ah lá, configurou, dá um aqui novamente, ah lá, tá inicializando, já tá rodando. Vou pôr aqui, ah lá, tem dois, aqui provavelmente tem um e aqui tem mais um. Então, o funciona dessa forma. na nossa aplicação podemos fazer uma alteração pra que pra fazer um teste com o init container se eu tenho conexão com o meu banco mongo se eu não tiver conexão com o meu banco mongo eu nem inicializo o meu pod não inicializo o container lá que vai ser executado no meu pod vamos fazer essa alteração no próximo vídeo

---

← [Init Container](../m16-o-ciclo-de-vida-de-um-pod/dp15-m16-a04-init-container.md) · [Init Container](../m16-o-ciclo-de-vida-de-um-pod/dp15-m16-a06-init-container.md) →
