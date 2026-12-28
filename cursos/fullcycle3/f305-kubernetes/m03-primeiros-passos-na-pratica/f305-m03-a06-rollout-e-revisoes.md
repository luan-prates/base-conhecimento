---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Kubernetes"
modulo: "Primeiros passos na prática"
aula: 6
titulo: "Rollout e Revisões"
duracao: "08:19"
status: transcrita
conteudo_id: 6851
video_id: "ed08417f-9432-4948-bc72-f580b664ad74"
temas: []
---

# Rollout e Revisões

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Kubernetes](../f305-kubernetes.md) › [Primeiros passos na prática](f305-m03-primeiros-passos-na-pratica.md)

← [Implementando Deployment](../m03-primeiros-passos-na-pratica/f305-m03-a05-implementando-deployment.md) · [Entendendo o conceito de services](../m04-services/f305-m04-a01-entendendo-o-conceito-de-services.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora que já deve ter ficado um pouquinho mais claro pra você a diferença entre o deployment, entre o replica set e os pods e como funciona essa dinâmica, uma coisa pode ter passado aí pela sua cabeça que é o seguinte, Wesley, eu subi uma versão nova no meu deployment, mas a parada é a seguinte, deu erro, tem um bug, eu preciso voltar imediatamente a minha versão anterior. Como que eu consigo fazer isso? Eu vou ter que ir lá no meu deployment, mudar o nome da minha imagem e aplicar de novo o deployment? Como é que funciona isso aí? Então, na realidade, o Kubernetes, obviamente, ele já pensou sobre isso. Então, o que eu quero mostrar aqui pra você é o seguinte, como que você consegue pegar a lista do histórico de tudo que está acontecendo das suas versões pra você conseguir trabalhar?

**[01:00]** Olha só que interessante, você chega aqui, você vai dar um kubectl, rollout, history, aqui você vai colocar o tipo do objeto, então aqui eu vou colocar deployment, aqui pra mim, e o nome do meu deployment. Como que é o nome do meu deployment? Esse é o goalserver, né? Então, vou dar um enter, e olha só que interessante, ele trouxe aqui pra mim que eu tenho duas revisões, e sim, a primeira vez eu subi uma versão latest e depois eu subi aqui a minha tag v2, legal? Então, eu sei que, no final das contas, eu estou nessa minha última versão. Agora, como que eu consigo voltar pra minha versão anterior? Então, primeiramente, eu quero que você lembre aqui, deixa eu botar meus pods, kubectl get pods, pra você lembrar bem o nome de algum pod, 4h5f8. Então, o que vai acontecer nesse caso?

**[02:03]** Eu consigo rodar um comando chamado kubectl rollout, nesse caso, eu posso fazer algumas coisas. Nesse meu rollout, eu posso dar um undo, aí eu vou colocar deployment, o nome do meu deployment e como que é o nome do meu deployment? goalserver. O que vai acontecer? Ele vai voltar pra última versão que ele estava rodando. Então, vamos lá, o undo, ele volta pra última versão. Mas, vamos imaginar que eu queira voltar pra uma versão específica, eu posso colocar "-to.revision", igual o número da revisão que eu quero voltar. Nesse caso, eu não quero nem colocar o número da revisão, vou dar um undo, ele vai voltar pra minha versão.

**[02:57]** Então, vou dar um enter agora aqui, ele está aqui, rollback, agora vou dar um get pods e olha só o que está acontecendo. Ele mostrou aqui que ele está terminando alguns pods e ele está criando outros aqui pra mim. Então, se você olhar aqui, ele já matou esses caras e vamos ver a versão que esse cara está rodando? Vamos lá, kubectl describe pod, vou passar aqui e você vai ver aqui que a versão que nós estamos rodando, toda hora eu sofro pra achar, é a versão latest, ou seja, a gente voltou uma versão rodando esse comando. Então, um comandinho, você volta e você pode escolher qual a revisão que você está trabalhando. Já que a gente voltou, olha só que interessante, eu posso dar um kubectl get replica sets e olha só o que aconteceu. Aquela réplica 7 que antes estava lotada, 10, 10, 10, o que aconteceu com ela? Simplesmente ela zerou e a gente voltou aqui utilizar o réplica 7 mais antigo que estava com a nossa versão 1, mas eu ainda mantenho a versão 2. Sobre o histórico, olha só como é que ficou agora aqui.

**[04:26]** Agora eu tenho aqui a revisão 2 e 3, sendo que a revisão 3 é essa versão rodando agora, mas se eu quiser, eu posso dar um rollout undo, cadê? Undo e eu vou colocar aqui o menos menos revision, menos menos true, traço revision e é igual a revisão 2, eu quero voltar. Então, vou dar um enter aqui, ele vai dar aqui rollback, vou pegar o réplica 7, olha que interessante, desired, aqui vamos ver ele alterando, agora eu quero pegar aqui meus pods, não era o réplica 7, era aqui os meus pods e 14 segundos atrás, então quer dizer que ele já matou os meus pods e mudou novamente a versão kubectl, describe pod e eu vou colocar esse cara aqui e a gente já vai ver a imagem novamente, que é a imagem v2. Então galera, eu acho que ficou claro aqui pra vocês como que você consegue trabalhar e controlar a versão do seu réplica 7. Uma coisa interessante que dá pra você ver aqui, é que para cada elemento que você acaba trabalhando, você consegue ver os eventos que estão acontecendo. Então, olha só que interessante, se eu chegar aqui em kubectl, get deployment, describe deployment, go server, ele vai trazer aqui pra mim o meu deployment, ele vai falar aqui pra mim

**[06:14]** olha, ele vai poder ficar aqui o rolling update strategy, ou seja, ele vai ficar 25% disponível conforme os outros 25% vai subindo, mas o mais importante de tudo, é aqui ó, réplicas, 10 réplicas, ele mostra quanto não estão disponíveis aqui pra gente e o mais bacana aqui pra gente é o seguinte, olha os eventos, então ele fala que esse camarada, 23 minutos atrás, ele escalou pra 10 réplicas 7, depois aqui escalou pra 3, 2, 1, tá vendo, ele vai mostrando tudo que vai acontecendo com o deployment em relação de scale up, scale down, basicamente quando ele cria um novo, faz uma alteração ele manda matar e quando ele sobe novamente, estão esses caras aqui pra gente, então ele mostra essas alterações e a gente consegue inclusive ver qual é o réplica 7 que ele está trabalhando, então isso aí galera, eu acho que é uma super boa, pelo menos pra você entender um pouquinho mais sobre as informações que a gente tem, uma coisa interessante é que a gente está aqui na quarta revisão aqui do nosso deployment. Maravilha?

**[07:34]** Galera, da onde que você tirou quatro revisões Wesley? Porque é o seguinte, olha só, se eu der um rollout history aqui, você vai ver que eu tenho a revisão 3 e 4, porque a gente foi dando o undo, 3 e 4 e eu quero saber qual revisão que eu estou rodando, você vai ver que eu estou na minha revisão 4, que é a 4 que está nesse momento aqui no meu kubernetes. Maravilha? Então isso aqui eu tentei dar uma detalhada, passar um pouquinho os conceitos que estão por trás, pra você não ficar com muita dúvida, entender que tem um monte de mágica por trás. Maravilha? Um grande abraço e a gente se fala!

---

← [Implementando Deployment](../m03-primeiros-passos-na-pratica/f305-m03-a05-implementando-deployment.md) · [Entendendo o conceito de services](../m04-services/f305-m04-a01-entendendo-o-conceito-de-services.md) →
