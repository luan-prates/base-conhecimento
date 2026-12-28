---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Kubernetes"
modulo: "Primeiros passos na prática"
aula: 4
titulo: "O problema do ReplicaSet"
duracao: "06:05"
status: transcrita
conteudo_id: 6849
video_id: "d5636791-dc61-4235-a499-ee92a80c0e65"
temas: []
---

# O problema do ReplicaSet

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Kubernetes](../f305-kubernetes.md) › [Primeiros passos na prática](f305-m03-primeiros-passos-na-pratica.md)

← [Criando primeira ReplicaSet](../m03-primeiros-passos-na-pratica/f305-m03-a03-criando-primeira-replicaset.md) · [Implementando Deployment](../m03-primeiros-passos-na-pratica/f305-m03-a05-implementando-deployment.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Eu espero que você realmente esteja gostando do que a gente está fazendo aqui. E agora que você entendeu a ideia principal de quando a gente está falando de Replica 7, a gente já tem aqui as nossas 10 réplicas aqui funcionando, a parada é o seguinte. Qual que é o, entre aspas, problema do Replica 7? Eu quero fazer isso na prática, para deixar isso mais claro para você, tá? Vou fazer o seguinte, eu vou entrar aqui no meu server.go e eu vou colocar aqui, hello full cycle, e colocar 3 exclamações agora, legal? Eu vou dar um docker build, a docker build não, é docker build hello.go aqui, etc.

**[00:53]** Mas eu vou colocar aqui uma tag chamada de v2, legal? Então vamos lá, e perceba, eu estou gerando uma nova imagem aqui para o nosso, da nossa aplicação. Gerei uma nova versão aqui para a nossa aplicação, e agora eu vou dar um push dessa nova versão lá para o docker hub. Então vou dar aqui um docker push, colocar aqui essa minha versão nova, e tudo bem. Maravilha, não tem nada de errado com isso, gerei uma versão nova da minha aplicação, estou feliz com o tentaço. Estou rodando no kubernetes, mas agora que eu tenho isso, o que eu vou fazer no final das contas? Eu vou mudar esse cara aqui, latest, para minha v2, perfeito?

**[01:41]** Agora, o que eu vou fazer, deixa eu até colocar aqui para ficar melhor a minha explicação. Vou dar um kubectl get pods, percebam os nomes desses pods, ok? 4HWK, 147 minutos aqui que foi criado. Então o que eu vou fazer agora? Eu vou dar um kubectl apply-f k8s replica 7. Vou dar um enter, configurei o meu replica 7 com a versão nova da minha aplicação. Ou seja, está aqui com a versão v2 agora aqui. Agora, o que eu vou fazer? Eu vou dar um kubectl get pods, e olha só o que está acontecendo. Os meus pods que estão rodando com a versão 1 não foram trocados, eles ainda estão rodando.

**[02:34]** Mesmo que o meu replica 7 esteja com a versão mais recente. Eu vou mostrar um exemplo mais claro aqui para você. Eu vou copiar o código desse pod aqui, vou dar um kubectl describe pod, e vou dar um enter aqui. Ele vai descrever tudo que tem nesse pod. E agora, você vai ver que em algum momento ele vai falar qual é a imagem. Ele está falando que é um replica 7 e tudo mais. Cadê a minha imagem? Imagem, imagem, imagem. Nossa, eu estou muito louco, né? Onde está a minha imagem? Jesus! Ah, está aqui. Aqui, imagem ID. Ele está trazendo aqui para a gente.

**[03:20]** Aqui, imagem. Estava na minha frente e eu não estava conseguindo ver. Maravilha! Então, perceba que eu estou com a imagem antiga. Agora, o que eu vou fazer aqui no meu camarada? Eu vou fazer o seguinte. Vou dar um kubectl get pods. Vou matar esse cara aqui. Vamos lá. kubectl delete pod. E vou remover esse cara aqui para a gente. Agora, vou dar um kubectl get pods. E você vai ver que esse cara aqui foi criado. Legal? Agora, vamos dar um describe nesse cara aqui.

**[04:06]** Vou dar um kubectl describe pod. E aqui no describe pod, vai eu ficar procurando a imagem. Nesse describe pod, esse pod aqui subiu com a versão 2. Então, o que você pode concluir com isso? Se você tem um Replica 7 rodando com uma porrada de pod. Você troca a versão da imagem desse Replica 7 para mudar a aplicação. A única forma de você conseguir pegar a versão nova é matando cada um dos pods. Para que o Replica 7 gere novos pods. E aí sim, ele vai gerar com as novas imagens.

**[04:53]** Com as novas versões. Então, espero que tenha ficado claro. Até vou repetir para tentar deixar o mais claro. Quando eu tenho um Replica 7 e ele sobe 5 pods para mim. Esses pods vão ficar rodando. E eles estão com a imagem 1, por exemplo. Se eu mudar e aplicar um Replica 7 com a versão 2 da imagem. Esses pods aqui ainda estão rodando. Para eu conseguir fazer esses caras ir na imagem 2. Eu mato um e esse cara vai subir com a versão 2. Mato esse, ele vai subir com a versão 2. Mato esse, assim vai. É isso que acontece com o Replica 7. E já dá para perceber que é um super problemão. Porque afinal de contas, você não vai sair pod por pod.

**[05:39]** Matando somente para o Replica 7 recriar aquele pod com a versão nova da sua imagem. Mas acredite, nem tudo está perdido ainda. No próximo vídeo eu vou mostrar para você como você consegue contornar esse problema. Vamos lá? Então, próximo vídeo.

---

← [Criando primeira ReplicaSet](../m03-primeiros-passos-na-pratica/f305-m03-a03-criando-primeira-replicaset.md) · [Implementando Deployment](../m03-primeiros-passos-na-pratica/f305-m03-a05-implementando-deployment.md) →
