---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Ciclo de Vida do Pod"
aula: 6
titulo: "Post Start e Pré Stop - No Kubernetes"
duracao: "07:30"
status: transcrita
conteudo_id: 800
video_id: "d6281ce0-978b-457e-bae7-5439dd64392f"
temas: []
---

# Post Start e Pré Stop - No Kubernetes

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Ciclo de Vida do Pod](dp06-m13-ciclo-de-vida-do-pod.md)

← [Post Start e Pré Stop](../m13-ciclo-de-vida-do-pod/dp06-m13-a05-post-start-e-pre-stop.md) · [Init Container - Introdução](../m13-ciclo-de-vida-do-pod/dp06-m13-a07-init-container-introducao.md) →

## Conteúdo

Link para o capturador de WebHook

 

https://webhook.site/

 

Manifesto exemplo:

 

 

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: nginx
spec:
  selector:
    matchLabels:
      app: nginx
  template:
    metadata:
      labels:
        app: nginx
    spec:
      containers:
      - name: nginxx
        image: nginx
        ports:
        - containerPort: 80
---
apiVersion: v1
kind: Service
metadata:
  name: nginx
spec:
  selector:
    app: nginx
  ports:
  - port: 80
    targetPort: 80
    nodePort: 30000
  type: LoadBalancer
```

## Transcrição

**[00:00]** Vamos lá então ver como é que funciona o post start e o pré-stop. Eu vou fazer o seguinte, eu tenho aqui o cluster Kubernetes rodando e eu tenho aqui o manifesto que vai estar aí na plataforma para você poder executar. Pode utilizar qualquer cluster Kubernetes sem problema nenhum. Então aqui é um deploy comum com o Nginx e agora eu vou colocar o post start e o pré-stop. vou colocar o post start e o pré stop eu vou fazer o seguinte eu vou vir aqui e vou executar aqui o kubectl get pod só pra você ver aqui beleza e eu vou utilizar aqui um serviço que se você nunca utilizou recomendo que você veja aqui que é o webhook.site que que é esse cara esse webhook.site ele gera um endpoint aqui onde você consegue disparar requisições HTTP para esse endpoint que está aqui.

**[00:52]** E ele mostra todo o corpo da requisição que foi enviada e também com as informações de header. Então, serve bastante para você testar aqui requisições. de header então serve bastante para você testar aqui requisições eu vou fazer o seguinte eu vou colocar aqui no meu manifesto um post start um pré-stop fazendo uma requisição lá para o endpoint e para especificar o meu ciclo de vida o meu post start e o pré-stop, eu vou definir aqui no life cycle e eu vou colocar aqui, post start, e aí eu vou definir que eu vou executar um comando, certo? Vou definir aqui o comando e aqui eu posso colocar uma lista de comandos. Eu vou botar aqui em colchetes, que para mim é melhor, mas você pode colocar ali também na lista, certo? Então eu vou colocar vou colocar aqui, ó, barra bin, barra sh, para executar o comando.

**[01:50]** Vou passar aqui o parâmetro, na vírgula, vou colocar aqui, menos c, vou passar aqui depois o meu comando, que vai ser o curl, aí eu vou botar aqui o meu comando completo, certo? Vai ser o clou, aqui passando, pera aí, deixa eu botar aqui http, deixa eu pegar lá o link que é mais fácil, né? Vou botar aqui, cadê? Aqui, mais fácil, é esse carinha aqui, certo? Opa! E aí eu vou botar aqui o clou e aí eu vou botar aqui a protocol a menos botar aqui menos x como botar maiúsculo na menos x post coloca aqui o endpointção e eu vou botar aqui post start exec certo aí eu vou fechar aqui beleza eu vou até copiar esse comando porque eu vou utilizar ele aqui embaixo também no pré-stop e aí eu vou colocar aqui o exec e vou colocar o comando também colocar aqui tanto na execução na inicialização quanto no encerramento e aí aqui eu vou botar post stop certo aqui no caso vai ser pré-stop né pré-stop e o post start exec certo e aí eu vou fazer o seguinte eu vou agora vir aqui cubctl apply menos f botar aqui o meu deployment vou executar ele aqui beleza aqui ele vai executar o cubctl

**[03:40]** get pod tá ali criando vamos dar uma olhada? Aqui, já até apareceu aqui. Quando eu executei aqui a criação, ele já botou aqui o post start exec. Ou seja, no momento em que ele inicializou, ele fez a chamada aqui para mim. Se eu vir aqui, colocar kubectl delete pod, deletar aqui o pod, ele vai mostrar para mim o pré-stop. Então, eu consigo interceptar aqui a requisição. Inclusive, ele me disparou aqui o post-start, porque ele criou aqui agora um outro container. Então é assim que eu consigo interceptar aqui os eventos de inicialização do meu pod e também de encerramento.

**[04:34]** E aí o que eu posso fazer aqui? O que eu quiser, porque eu estou trabalhando aqui com a execução de comando. Então eu posso colocar aqui sem problema nenhum. Agora, eu vou botar aqui de propósito para ir ruim, para dar erro aqui que vai acontecer deixa eu ver aqui eu vou executar um ctrl delete menos f deployment para a gente ver aqui o que que vai acontecer e eu vou fazer o seguinte vamos lá, Ctl, apply agora de novo, deployment, opa deixa eu ver aqui, está dizendo que a porta já está alocada, a putz, foi aqui no meu, no meu service, deixa eu deletar aqui de novo, ctrl delete, menos f deployment, beleza, ctrl apply, menos f deployment, agora ele criou, vamos ver agora o seguinte, o meu endpoint está errado, vamos ver o que vai acontecer aqui, ele está aqui em execução, provavelmente ele recebeu aqui a chamada, mas eu vou fazer aqui o seguinte, eu vou mudar aqui o comando, faz certo que dá certo, vou fazer o comando errado, ou melhor, vou botar aqui, dessa forma, beleza? Vamos lá, deixa eu executar aqui o delete de novo e agora eu vou executar o apply agora tem que dar erro se eu vir aqui cubctl get pod e deu erro no post start como é que eu faço para verificar qual o erro que aconteceu se eu vir aqui cubctl

**[06:17]** describe pod eu consigo ver já algumas informações aqui mostra aqui pra mim ó que falhou e mostra aqui ó que pegou a imagem tal beleza falhou aqui na execução eu não sei exatamente o que aconteceu só vai mostrando aqui é que falhou e vai restartando vai mostrando aqui em loop que deu erro como é que eu faço para ver essa informação de forma mais eficiente, mais assertiva? Eu executo aqui o kubectl, get pod, coloco aqui o nome do meu pod e aí eu vou naquele classicão, menos o, emul. E aqui, ó, aqui ele começa a me dar o erro no state. Ele me diz o comando que eu executei e ele fala, olha, eu não achei aqui esse comando CUR not found.

**[07:11]** Então, aqui, se você quiser saber o erro na hora de executar o seu lifecycle hook, o post start, ele vai mostrar aqui também. Então, é só você verificar aqui e implementar onde você achar que faz sentido para você interceptar os eventos do seu pod.

---

← [Post Start e Pré Stop](../m13-ciclo-de-vida-do-pod/dp06-m13-a05-post-start-e-pre-stop.md) · [Init Container - Introdução](../m13-ciclo-de-vida-do-pod/dp06-m13-a07-init-container-introducao.md) →
