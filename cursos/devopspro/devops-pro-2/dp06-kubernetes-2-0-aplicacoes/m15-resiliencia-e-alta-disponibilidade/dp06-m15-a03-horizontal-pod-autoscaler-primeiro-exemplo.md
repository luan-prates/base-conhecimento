---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Resiliência e Alta Disponibilidade"
aula: 3
titulo: "Horizontal Pod AutoScaler - Primeiro Exemplo"
duracao: "21:39"
status: transcrita
conteudo_id: 824
video_id: "b0ce0013-fcc5-4f62-bc56-cd4a6ee4f9ef"
temas: []
---

# Horizontal Pod AutoScaler - Primeiro Exemplo

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Resiliência e Alta Disponibilidade](dp06-m15-resiliencia-e-alta-disponibilidade.md)

← [Horizontal Pod AutoScaler - Introdução](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a02-horizontal-pod-autoscaler-introducao.md) · [Horizontal Pod AutoScaler - Scale Up e Scale Down](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a04-horizontal-pod-autoscaler-scale-up-e-scale-down.md) →

## Conteúdo

Manifesto Inicial

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web
spec:
  replicas: 1
  selector:
    matchLabels:
      app: web
  template:
    metadata:
      labels:
        app: web
    spec:
      containers:
      - name: web
        image: fabricioveronez/simulador-do-caos
        ports:
        - containerPort: 3000
        resources:
          requests:
            cpu: 500m
            memory: 512Mi
          limits:
            cpu: 500m
            memory: 512Mi
---
apiVersion: v1
kind: Service
metadata:
  name: web
spec:
  selector:
    app: web
  ports:
  - port: 80
    targetPort: 3000
  type: LoadBalancer
```

## Transcrição

**[00:00]** Bom, então vamos lá. Vamos começar aqui a trabalhar com o HPA, o Horizontal Pod Autoscaler. Eu tenho aqui um cluster Kubernetes rodando na DigitalOcean. Como eu disse, eu recomendo que você utilize o ambiente de cloud, por conta dos recursos computacionais de cada worker node, por conta do metric server. Apesar que o metric server você pode rodar no ambiente local, mas principalmente por conta dos worker nodes. Você pode rodar em local, não tem problema nenhum, mas eu recomendo que você utilize o ambiente de cloud, certo? Pelo menos nesse capítulo aqui. No caso, você precisa ter também o metric server instalado no seu ambiente, então se eu vir aqui, Cubicetel topnodes ele vai mostrar aqui para mim as métricas a gente já fez isso lá no módulo de gerenciamento de recurso a gente já trabalhou lá com métrico serve é só você dá uma olhada lá como fazer instalação no ambiente é da mesma forma só tem que aparecer esse carinha aqui certo e se eu executar aqui agora com o ctr get all a gente vai ver que eu já tenho aqui o deploy de uma aplicação aqui ó eu tô rodando aqui nada mais nada menos do que o nosso simulador do caos a nossa aplicação que simula em ambientes caóticos no cluster kubernetes então eu vou pegar aqui o ip desse load balancer já está até aqui eu abri aqui para ver se estava funcionando já está aqui é funcionando a gente vai conseguir aumentar cpu aumentar a memória e ver como é que vai funcionar o hpa certo é o manifesto que eu utilizei aqui ele está aqui no vs code foi esse aqui que eu utilizei restringindo aqui 500 micro 500

**[01:51]** mil cores de CPU e 512 megas de memória RAM tanto no limite quanto no request e aqui é só basicamente um deploy como a gente já fez várias vezes do simulador do caos de qualquer forma, vai estar aí embaixo esse manifesto pra você fazer aí a criação do ambiente e seguir passo a passo aqui junto comigo, certo? Então aqui nesse momento se eu rodar aqui a minha aplicação eu estou com uma réplica certo? Se eu vir aqui, ó, CubCTL GetPod, eu tenho aqui uma réplica certo se eu vir aqui ó kubectl get pods eu tenho aqui uma réplica se eu vir aqui agora e também executar o kubectl top pod beleza esse cara aqui tá com consumo baixinho de recurso mas eu posso estressar esse cara posso vir aqui ó watch kubctl get pode na ver aqui executar ele e começar a estressar ele deixa eu mudar aqui ao invés do guete eu vou botar o top a gente vê aqui o consumo de recurso só que a gente já fez eu só vou executar de novo para você ver aqui acontecendo vai, em algum momento, aumentar aqui o pico de CPU. Ele vai bater aí os 500 mili-cores, mais ou menos. Ele vai fazer a limitação de recurso, vai estrangular a aplicação.

**[03:17]** Ele demora um pouquinho, vocês sabem, a gente já fez isso aqui. Mas ele basicamente vai fazer aqui a limitação de recurso. Mas, ele não vai escalar a minha aplicação. Digamos que isso aqui seja um cenário com várias requisições acontecendo, a minha aplicação recebendo várias requisições, a minha aplicação iria começar a ter um tempo de resposta maior ou até não processar a informação e aí para dar conta do recado para poder balancear essa carga eu teria que escalar aqui a minha aplicação de forma horizontal e aí para isso no cenário que a gente viu até agora eu tenho que vir aqui e colocar manualmente a quantidade de réplicas e aplicar aqui dessa forma, vir aqui e executar o apply, eu não sei porque eu estou voltando aqui, é mais fácil, vir aqui direto, kubectl apply-f deployment, ele vai fazer aqui a troca na melhor vai fazer aqui a escala vai criar aqui e aí eu vou ter mais réplicas dando conta ali do recado recebendo as requisições por conta do balanceamento e tudo mais mas eu fiz isso aqui esse processo que eu acabei de fazer eu fiz manualmente eu tive que ir lá trocar no manifesto executar o comando para poder aumentar aqui a quantidade de réplicas e não é isso que eu quero fazer eu quero fazer isso automaticamente baseado nas métricas da minha aplicação aqui eu vou fazer baseado em cpu e memória vou utilizar o resource matrix então para

**[05:01]** isso o que que eu preciso fazer eu vou abrir aqui o VS Code, vou voltar aqui para uma réplica. Eu vou fazer até o seguinte, vou botar aqui duas réplicas para a gente seguir boas práticas de escala. Não, melhor, vou voltar aqui para um, porque eu quero simular aqui melhor o estresse da minha aplicação. Mas num cenário seguindo boas práticas teria que no mínimo dois, para eu ter uma contingência, ter uma réplica a mais caso tenha problema com alguma delas, mas beleza, aqui vou trabalhar com uma só, então o que vai acontecer aqui, eu vou agora adicionar o HPA, o Horizontal Pod Autoscaler, vem aqui, eu vou adicionar mais um objeto aqui no cluster Kubernetes E agora eu vou fazer a declaração como eu já fiz várias vezes API version No caso aqui, eu não vou trabalhar com o EPS V1 O HPA está em um outro API version Eu vou utilizar aqui o auto scaling no caso aqui auto scaling v2 certo é existem outras versões também existem outras outros api versions então é importante você ver qual é a versão do cluster k Kubernetes que você está utilizando. No caso aqui eu estou utilizando a 1.29.

**[06:27]** A gente vai trabalhar aqui com a versão 1.29 do Kubernetes. E agora, o que eu vou fazer aqui? Definir o API version. Vou definir aqui o kind, qual é o tipo de objeto que eu vou criar. Que no caso aqui vai ser o horizontal horizontal pode altos que ele certo esse cara aqui beleza deixa eu desabilitar aqui o o alto complete que o a minha ea meu gêmeo pra ele não ficar aqui completando pra mim certo então aqui eu vou botar o kind horizontal pod auto Scaler e agora vou botar aqui o meta data definir aqui o name não o nome do meu horizontal pode alto esquerda eu vou botar aqui web também e aqui eu vou botar o spec até agora tudo certinho igual a gente já fez em alguns outros objetos.

**[07:25]** Na verdade, em todos, né? Colocando a PayVolition, Kind, Metadata e Spec. Certo. Agora, o que eu vou fazer aqui? Eu vou definir, nessa regra aqui de HPA, eu tenho que definir o mínimo de réplicas e o máximo de réplicas que esse HPA vai criar dos meus pods. No caso aqui, como é que eu faço a definição? Eu vou utilizar o min réplicas, sugestivo, para colocar o número mínimo de réplicas. Vou colocar aqui um, claro, seguindo boas práticas, o ideal é colocar dois, mas como eu vou trabalhar aqui com análise de consumo, eu vou analisar o consumo para poder ficar ou não vou botar um só para ficar mais fácil né de estressar aqui a aplicação e aí é com esse mim réplicas bota aqui um e o Max réplicas eu vou colocar aqui como 10 eu quero no máximo 10 réplicas, quanto mais eu colocar aqui, mais ele vai ter a capacidade de escalar, certo? E aí, qual é a regra correta? Depende da sua aplicação, depende do cenário, é interessante fazer um teste de carga para você definir isso, certo? Então, vou botar aqui Max Replicas 10. E depois, o que eu vou botar aqui?

**[08:46]** O Scale Target Ref. Ou seja, a referência, qual vai ser os objetos de referência que eu vou utilizar aqui para escalar. Quem que o HPA, quem que o Horizontal Pod Autoscaler vai manipular. E aí, eu vou colocar aqui toda a estrutura do deployment vou botar aqui o API version que vai ser o apps v1 certo o kind no caso vai ser o deployment pô Fabrício mas você vai escalar os pods sim mas eu vou manipular o controlador deployment web que é quem tá gerenciando aqui os meus pods certo então aqui eu vou colocar a referência do meu deployment não dos pods ok também não vai ser do replica 7 porque quando a gente muda a versão na da aplicação eu mudo também o réplica 7 não faria sentido fazer isso não vou colocar aqui o depo lá imente Ok legal então coloquei aqui o scale target ref na e agora eu tenho que definir as métricas para escalar E aí eu posso colocar diversas métricas aqui. Eu vou trabalhar com apenas uma, mas poderia ser aqui um conjunto, certo?

**[10:07]** Então, aqui eu vou botar o tipo de recurso, vou botar aqui o type, vou botar aqui resource, certo? Dessa forma. Vou definir aqui o recurso que eu vou definir aqui para escalar, qual vai ser o recurso que eu vou metrificar para poder definir se eu vou escalar ou não. No caso aqui o nome vai ser CPU, que eu vou definir aqui a CPU como métrica. Vou botar aqui o tipo como utilização, no caso Utilization e aqui eu vou botar qual vai ser a métrica de utilização que eu vou definir para ele escalar. Então eu vou botar aqui 20%. Quando o meu HPA verificar que o meu pode ele está batendo 20% do consumo máximo que eu determinei ali pro meu resource request e aí é importante colocar aqui que ele vai verificar sempre a métrica em relação ao request então aqui ó por exemplo eu vou botar aqui ó eu vou até botar um número mais eu vou botar até um número aqui redondo tá eu vou botar aqui 50 porque porque aí quando eu botei como eu botei aqui 500 milicores quando ele bater 250 aqui por conta do request ele vai escalar se aqui o limite fosse 1 giga, certo? Ou melhor, 1.000 megacores, uma vcpu, ele não levaria em conta o 1.000 megacores.

**[11:53]** Ele vai levar em consideração sempre o request, não o limits, ok? É importante ter isso em consideração. Então, aqui eu vou botar 50, beleza? consideração então aqui vou botar 50 beleza e agora a gente vai aplicar esse cara cubctl apply menos f deplanet então ele vai verificar aqui as métricas do meu pod para verificar se ele vai escalar ou não se eu executar aqui cubctl get hpa horizontal pod out esquerda aqui no caso vou usar o short nem é mais fácil ele já começa aqui ó até essa verificação ele tá aqui ó ativo show abrir aqui ó ele está mostrando aqui o nome a referência na quem está verificando o target no caso está em 50% que ele ainda não sabe daqui a pouquinho ele aparece aqui o mínimo o máximo a quantidade de réplicas que eu tenho nesse momento certo eu vou botar aqui o get de novo e já está aqui verificando está em 5% mais ou menos do consumo e aí que eu vou fazer agora eu vou executar aqui um cubictl deixa eu botar aqui o watch botar aqui um watch cubictl gethpa e também vou botar um get pod certo dessa forma aqui ok e agora vamos estressar a aplicação eu vou ver aqui e vou botar um alto consumo de CPU que que vai acontecer agora ele vai verificar aqui o consumo e quando bater ali os 500 mil cores ou quando bater mais ou menos ali

**[13:35]** 250 mil cores ele vai bater na ele vai chegar naqueles cinquenta por cento ele vai chegar nos cinquenta por cento aqui do target já que é o request a lá já começou a fazer ó bater em cento e poucos por cento e já começou aqui ó a escalar a minha aplicação aumentar a escala da minha aplicação e aí o que que ele faz aqui depois que ele começa a escalar aqui a aplicação aí vai escalando vai escalando, até ele bater aqui, até o target, o consumo de CPU total de todas as minhas réplicas, bater aqui 50% ou menos, estabilizar aqui o consumo. Já está em 50%, daqui a pouco ele vai começar a baixar, até porque a aplicação vai deixar de consumir a quantidade de recurso computacional, que vai, o ciclo do estresse vai eliminar já começou aqui no zero, mas deixa eu estressar aqui de novo, pra gente ver eu vou botar aqui um autoconsumo vou rodar aqui de novo pra começar a estressar mais réplicas certo? E aí ele vai ficar escalando até esse total aqui do target bater ali por volta dos 50 porcento levando em conta sempre o total de consumo aqui do meu pode ele vai pegar aqui no caso é o 500 eu tenho aqui vezes quatro vai dar mais ou menos aí dois mil eores e aí a aplicação total também de consumo tem que dar menos que 2 mcores, ou melhor, menos que 1000 mcores, certo?

**[15:15]** Então ele vai fazer essa conta, já está aqui em 99 de novo, porque eu estressei várias instâncias, várias réplicas e ele vai começar aqui ó a escalar até tá com o consumo aqui baseado nesse target se eu vir aqui agora pegar aqui um outro terminal é cubctl top pod a gente vai ver aqui o consumo eu tenho dois aqui ó com mil milicores ou seja estourando lá o consumo por isso que ele tá aqui ou melhor tava né com mais ou menos ali aqui ó já foi diminuindo mas ele tava ali com 100% né então ele foi escalando aqui até ter um dois três quatro cinco seis sete oito deixa eu ver se eu consigo estressar aqui mais vezes pra gente ver ele batendo ali em dez deixa eu rodar aqui, ó, várias vezes beleza aqui, ó, bom ih, detonei aqui uma aplicação enfim, fiz um caos aqui, o Braille, fiz um monte de besteirinha aqui mas não tem problema, se eu executar aqui de novo, vamos ver já começou a aumentar então aqui, mas não tem problema se eu executar aqui de novo vamos ver, olha lá, já começou a aumentar, então aqui daqui a pouco, olha lá ele vai ver que aumentou e vai começar aqui a aumentar de novo batendo o máximo aqui de 10, então é importante você ter em mente essa regra dele de escala ele sempre vai pegar ali o, vai mirar aqui no target e vai tentar sempre estabilizar, aumentando e também diminuindo o número de réplicas.

**[16:53]** Porque se eu ficar aqui muito tempo sem estressar a minha aplicação, sem fazer nada aqui e ele diminuir o, e ele bater aqui por volta do zero, ou menos de 50, ele vai começar a reduzir o número de réplicas, buscando ali o equilíbrio que é em torno de 50%, certo? E aí, com isso, eu não precisei, em momento nenhum, mexer aqui no Cluster Kubernetes para escalar a aplicação. Eu simplesmente fiquei aqui fazendo requisição, fazendo requisição, Em momento nenhum, mexer aqui no Cluster Kubernetes para escalar a aplicação. Eu simplesmente fiquei aqui fazendo requisição, fazendo requisição. Aqui, top e pós. Já está tudo aqui voltando ao normal. Ele vai começar a diminuir aqui o número de réplicas depois.

**[17:45]** Ele tem uma janela de estabilização, que é mais ou menos torno de cinco minutos mais ou menos e aí vai começar a diminuir o número aqui de réplicas vamos esperar ele fazer isso aqui é deixar e começar a diminuir para você ver isso aqui acontecendo eu vou até colocar aqui com um cheio pra ficar aqui aparecendo vou dar uma acelerada e aí você vai ver acontecendo. Aqui, ó. Você vê que ele já começou a diminuir aqui o número de réplicas. Então, ele vai começando ali, ó. Começou a terminar aqui. E ele vai manter aqui, no caso, tá em 1. Eu botei aqui 1. Ele vai começar aqui a tirar, ó. E vai ficar com apenas um em execução. Então, basicamente, é assim que funciona o HPA. Agora, eu posso também fazer o seguinte, eu posso alterar aqui o meu target, a métrica que eu estou utilizando aqui, ao invés de ser CPU CPU eu posso botar aqui como memory eu posso colocar aqui para ele monitorar a memória e aí eu vou até fazer o seguinte eu vou ter que aumentar aqui também né a minha memória para 1.5 gigas né porque o meu o meu simulador do causa ele joga isso pra ele joga a aplicação pra mais um giga de consumo se eu colocar é mais que o melhor colocar menos que isso ele vai estourar na ele vai dar um alto ao time membro então vou botar aqui um pouco mais então tem que ter essa preocupação em relação ao target então eu vou colocar aqui ó o target para memória não o nome

**[19:28]** do recurso para memória e a gente vai começar a ter a métrica baseada em memória chover aqui ó não cria clube ctr apply menos f deployment. Emo ele vai fazer aqui a alteração, deixa eu ver aqui, kubectl get hpa, ele já vai estar aqui novamente, eu posso ver aqui o describe, kubectl describe hpa, certo, web, aqui, ele vai inclusive me dar os eventos aqui em relação às métricas, como é que está aqui o comportamento, aqui eu consigo ver mais informações. E agora, eu vou executar aqui o mesmo comando ótico que a gente vê aqui acontecendo.

**[20:16]** Vem aqui o HPA, ele já está aqui com as métricas, já está aqui. Então, eu vou fazer o seguinte, eu vou agora aumentar aqui o consumo de memória, aumenta aqui o consumo de memória, vamos ver o que vai rolar, ele daqui a pouco vai aumentar aqui o consumo, e ele vai escalar aqui a aplicação, mas agora baseado em memória, não em CPU. Como eu disse, dá para você utilizar Custom Metrics disse dá para você utilizar custom matrix dá para você utilizar external matrix também e também dá para utilizar o KEDA mas aqui é o modo nativo do kubernetes ela 69 e já começou a escalar vai ter basicamente aqui o mesmo efeito do CPU e vai escalar até manter o equilíbrio entre as réplicas e depois ele vai começar a diminuir a escala depois daquela janela de estabilização você vê que cara é um recurso fantástico quando a gente quer trabalhar com aplicações escaláveis com aplicações de grande porte se você quer ser profissional de Elite você tem que saber trabalhar com HPA então pega agora dá uma pausa exercita aqui o que você viu começa a estressar a aplicação pega uma aplicação sua também começa a estressar ela e ver o comportamento aqui no cluster kubernetes para você ver como é que é iradíssimo como ajuda muito é no seu dia a dia

---

← [Horizontal Pod AutoScaler - Introdução](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a02-horizontal-pod-autoscaler-introducao.md) · [Horizontal Pod AutoScaler - Scale Up e Scale Down](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a04-horizontal-pod-autoscaler-scale-up-e-scale-down.md) →
