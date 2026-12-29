---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Resiliência e Alta Disponibilidade"
aula: 11
titulo: "Node Affinity - Prática parte 01"
duracao: "16:21"
status: transcrita
conteudo_id: 832
video_id: "8fe05b09-6507-49da-80cd-146ee989edfe"
temas: []
---

# Node Affinity - Prática parte 01

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Resiliência e Alta Disponibilidade](dp06-m15-resiliencia-e-alta-disponibilidade.md)

← [Node Affinity - Introdução](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a10-node-affinity-introducao.md) · [Node Affinity - Prática parte 02](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a12-node-affinity-pratica-parte-02.md) →

## Conteúdo

Manifesto de Exemplo

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web
spec:
  replicas: 10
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
        image: fabricioveronez/web-color:blue
        ports:
        - containerPort: 80
        resources:
          requests:
            cpu: 500m
            memory: 512Mi
```

 Tabela de operadores

https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/#operators

## Transcrição

**[00:00]** Bom, então vamos lá. Vamos começar aqui então a trabalhar com o Node Affinity. Eu vou fazer aqui o seguinte, eu vou voltar aqui no meu terminal e agora eu vou adicionar algumas labels a mais aqui no meu processo, aqui no meu ambiente. Lembrando que eu tenho aqui seis worker nodes, então eu vou fazer o seguinte, eu vou pegar aqui alguns comandos deixa eu botar aqui ó deixa eu colocar aqui no notepad que aí eu executo tudo passo a passo mas só para a gente ver o que que eu vou fazer aqui eu vou pegar aqui o nome de todos os meus worker nodes e eu vou colocar aqui beleza vou tirar aqui todas essas informações aqui ok vamos lá certo e aí eu vou fazer o seguinte agora eu vou trabalhar com três labels diferentes aqui. Eu vou trabalhar com o...

**[01:05]** com o Disk Type, certo? Aqui, ó, Disk Type. Vou trabalhar também aqui com o GPU Process, certo? Para dizer aqui que eu tenho processamento de GPU verdadeiro ou falso naquele worker node, para dizer que eu tenho ele habilitado e eu vou colocar aqui também região a Fabrício mas putz essas máquinas aí elas têm região e tal da própria do próprio Azure né mas beleza tem mas eu vou colocar aqui essa label específica para caso você não esteja utilizando o Azure não esteja utilizando o acaece você consiga reproduzir aí também então eu tenho esses três eu tenho esses seis aqui o worker note e eu vou adicionar essas leis bol colocar aqui em cada um deles esses esses comandos então vou colocar aqui primeiro nesse 6 para especificar aqui o GPU process já que o disk type eu já tenho aqui especificado em cada um deles lembrando que esses três aqui eles estão com SSD e esses três aqui estão com o HD então agora eu só vou alterar aqui a relação Aqui, aqui, aqui e aqui nesses outros dois, certo?

**[02:51]** E aqui eu vou intercalar. Eu vou pegar aqui o GPU Process, vou colocar aqui também. Aqui eu vou botar como verdadeiro e aí eu vou colocar aqui intercalando, certo? verdadeiro e aí eu vou colocar aqui intercalando certo 024 e vão ter aqui como o verdadeiro ou seja eles vão estar com o GPU process habilitado e aqui o 1 3 e 5 vai estar como falso certo pegar aqui botar aqui também e aí beleza então agora eu tenho aqui os comandos na para executar aqui na adição de label em cada um dos meus workernodes aí eu vou copiar e vou colar aqui o comando beleza beleza vamos lá aqui cada um deles poderia colocar inclusive com shell script esse daqui né mas vamos fazer aqui dessa forma certo vamos fazer aqui assim beleza aqui eu vou adicionar aqui eu vou vou executar, ok botei aqui tudo como falso, então, ok botei aqui os meus é GPU process em cada um deles e agora eu vou alterar aqui, vou botar região deixa eu botar aqui região beleza a região, eu vou botar aqui região A vou botar aqui região A, vou botar aqui região A e região B.

**[04:29]** E aí eu também vou intercalar aqui região A, vou botar aqui, cadê? Região A, aqui eu vou botar região A, aqui eu vou botar region b aqui eu vou botar cadê region b e aqui region a e region aqui b só para ter uma só para alternar aqui né fazer aqui um pouco diferente e aí agora eu vou executar aqui também vamos lá beleza aqui vamos ver aqui também aqui no caso o 3 aqui no caso 4 e aqui o 4. E aqui, o 5.

**[05:25]** Certo? Esse aqui foi o nosso setup inicial. Ok? Então agora, vou abrir o meu VS Code e vou fazer o seguinte. Vou tirar aqui o Node Select e vou aplicar aqui no cluster Kubernetes. kubectl apply-f deployment. Executo aqui o kubectl get pod, ele vai listar aqui para mim, rodando em qualquer worker node, só coloco aqui, menos o, wide, aqui, eu tenho aqui, cada um rodando em qualquer worker node, aqui foi aleatório, porque eu não tenho o node selector. Agora eu vou fazer o seguinte eu vou utilizar o node affinity para gente criar essas afinidades com os nós baseado nessas regras para gente ver o como é que é o comportamento como é que muda o modo de endereçar as nossas aplicações. O primeiro que eu vou utilizar aqui vai ser um exemplo básico onde eu vou novamente utilizar a mesma regra, dá para ele executar a nossa aplicação só em worker nodes que tenham o disco SSD, que trabalhem com o disk type SSD então para isso eu vou mudar aqui eu não vou utilizar mais o Node Select eu vou utilizar o Affinity agora eu vou trabalhar com Node Affinity não vou trabalhar com o Selecto e aí qual vai ser um tipo de afinidade que eu vou especificar aqui Node Affinity Pô Fabrício mas tem outras afinidades tem a gente vai ver daqui a

**[07:06]** pouquinho mas agora a gente vai trabalhar com o node a frente e aqui no no dia seguinte eu tenho dois tipos de afinidade eu posso especificar a minha afinidade como é um rica aí ou seja como obrigatório ou eu posso botar como preferencial ou prefered certo onde eu vou botar que afinidade não é um não é obrigatória ou ela é obrigatória aqui no caso vamos trabalhar primeiro com required e já até autocompletou aqui para mim ó eu vou especificar como required during scheduling, ignored during execution. Meu inglês, assim, Joel Santana, é fantástico. Mas o que significa aqui?

**[07:51]** Significa que essa regra aqui de afinidade, ela é required, obrigatória, e durante o scheduling, ou seja, durante a definição de worker node onde eu vou executar, ou seja, durante o processo de scheduling do meu pod, onde o kubescheduler vai verificar os requisitos do nó para definir onde ele vai ser executado, mas é ignorado durante a execução ou seja, não importa se depois que eu estou executando o meu pod num worker node, esse worker node mude ali as regras mude ali as labels dele a execução do meu pod vai ser mantida, ele não vai ser reagendado, ele não vai ser reexecutado em outro worker node só porque mudou as características do meu worker node então toda essa regra aqui de afinidade ela vai ser aplicada durante o processo de scheduling, durante o processo de eleição do meu pod para ser executado num worker node, certo?

**[09:02]** e aí aqui em seguida eu tenho o node selector termos os termos onde eu vou especificar essa regra de afinidade para executar ali o meu pod no worker node e aqui eu posso colocar diversas regras mas aqui vou trabalhar com uma só eu vou trabalhar com uma só. Eu vou trabalhar com Match Expressions, ou seja, eu tenho que bater aqui essa regra no meu Worker Node. E aqui eu posso colocar a chave, que no caso vai ser o Disk Type. Eu vou colocar aqui a minha Label, a da minha lei boca vai ser disk type e eu posso colocar aqui o opereito na o operador aqui como eu disse eu posso colocar diversos operadores diferentes mas quais operadores eu posso utilizar tem uma tabela aqui no site deixa eu pegar aqui pra você ver aqui certo a cadeia que a tabela certa que a tabela de operadores eu tenho um in not in existe e o dos not exist e eu tenho também certo aqui ó o break down e o leite então então posso trabalhar com é operadores de igualdade não igualdade eu posso verificar se uma label ela existe aqui no meu worker node ou posso comparar também valores se é maior do que outro fazendo uma comparação de valores de maior ou menor certo então aqui no caso eu vou trabalhar com o

**[10:47]** operador IN certo e aqui eu vou colocar né especificamente o values que eu quero que ele tenha no caso aqui eu vou colocar o SSD certo então aqui eu só vou aceitar caso o meu nó né ele tenha meu worker node ele tem aqui o disk type igual a SSD então agora eu venho aqui vamos fazer aqui a mesmaar aqui o watch kubectl get pod certo? get pod menos o wide executo aqui vamos ver o que vai acontecer lá ele vai executar ele vai terminar aqui a execução e ele vai fazer todo o processo de reagendamento lembrando que eu tenho aqui quantas réplicas eu tenho aqui 8 réplicas então agora o que que eu vou fazer aqui eu vou botar aqui como 12 deixa eu botar aqui 12 do apply vou reagendar aqui e aí o que que vai acontecer vai acontecer a mesma coisa que rolou com o no site vai ter aqui alguns entende por quê Porque essa minha regra de afinidade ela é obrigatória ela é required ou seja se não tiver aqui a label com o disk type SSD, ele não vai eleger, ele não vai esquedular e não vai

**[12:30]** agendar o meu pod pra ser executado em nenhum o worker node, né? Então, isso aqui fica como um comportamento, fica como um requisito obrigatório. Eu posso alterar, né? Pra ao invés dele utilizar aqui o required ele utilizar o preferred aí dessa forma utilizando o preferred eu consigo especificar esse comportamento como opcional e aí o que acontece putz não tem ali o meu disk type como ssd e trabalha com h, não tem problema. Ele vai agendar e vai esquedular e vai executar da mesma forma. Mas aqui a gente só tem que mudar um pouquinho aqui a estrutura. Porque aí aqui, como eu estou trabalhando com preferência, eu tenho que definir aqui o peso da minha preferência.

**[13:24]** No caso aqui eu vou botar um a gente vai mudar isso aqui depois certo e aí eu coloco aqui no junto no campo também a minha preferência na qual vai ser aqui a preferência que eu tenho de execução e aí eu vou botar aqui a mesma coisa, Match Label, deixa eu botar aqui o Match Expressions, que no caso ele deixa de ser assim, e aí eu vou colocar aqui as expressões. Então você vê que muda um pouquinho quando é Required em relação ao Preferred. Eu boto o peso, boto a preferência, boto aqui o Match Expressions e aqui eu coloco as expressões. internet expressão e aqui eu coloco as expressões e aí agora se eu mudar aqui e executar de novo o apply ele vai reagendar ele vai executar novamente vai tá terminando aqui os meus pode vai entrar aqui em running mas você vai ver que aqui ó ele vai começar a executar aqui todos eles porque porque como agora é preferencial não tem problema cara não tem aqui nenhuma máquina disponível que tem é o disco SSD ele vai começar a colocar no que tenha o HD mas você vai ver que a maior parte dos podes vão estar em worker nodes que tenham o HD que se eu não me engano é o 0 1 e 2 vamos ver aqui ó eu tenho aqui ó 0 1 e 2 a porque que ele tá aqui distribuído de forma diferente né e não tá preferencial porque como eu fiz a atualização eu fiz o processo de atualização ele ele foi colocando em outras nos outros worker

**[15:06]** nodes que não tinham por conta dos meus pods anteriores estarem ainda em execução eu vou fazer o seguinte para a gente ver aqui o comportamento real eu vou deletar aqui kubectl delete-f deployment ele vai deletar todos aqui e a gente vai executar novamente aí você vai ver que ele vai estar preferencialmente no zero no 1 e no 2 nos worker nodes que tem ali o SSD a lá o cadê vamos ver aqui ó vamos lá ele tá aqui rodando cadê cadê ó tá aqui ó ó. Olha só. Ele tá aqui, ó. Muito mais na maioria. No 0, 2, o 1, o 1 aqui, ó. Tem alguns só, minoria no 5, no 3, no 5 e no 4.

**[15:54]** Por quê? Porque agora eu trabalhei com o Node Affinity utilizando o Preference, certo? Então, basicamente, né? Esse aqui são os recursos iniciais que você pode utilizar esse cara aqui da documentação essa tabelinha aqui eu vou colocar embaixo na plataforma para você ver melhor mas vamos agora para o próximo vídeo para ver mais configurações que eu posso utilizar com

---

← [Node Affinity - Introdução](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a10-node-affinity-introducao.md) · [Node Affinity - Prática parte 02](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a12-node-affinity-pratica-parte-02.md) →
