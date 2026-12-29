---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Mais recursos de Deploy no Kubernetes"
aula: 7
titulo: "Liveness Probes - HTTP"
duracao: "23:10"
status: transcrita
conteudo_id: 710
video_id: "f28f18f9-a361-4f22-b099-f001448949f1"
temas: []
---

# Liveness Probes - HTTP

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Mais recursos de Deploy no Kubernetes](dp06-m08-mais-recursos-de-deploy-no-kubernetes.md)

← [Liveness Probes - Introdução](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a06-liveness-probes-introducao.md) · [Liveness Probes - EXEC](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a08-liveness-probes-exec.md) →

## Conteúdo

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: simulador-do-caos
spec:
  replicas: 1
  selector:
    matchLabels:
      app: simulador-do-caos
  template:
    metadata:
      labels:
        app: simulador-do-caos
    spec:
      containers:
      - name: simulador-do-caos
        image: kubedevio/simulador-do-caos:v1
        ports:
        - containerPort: 3000
        livenessProbe:
          httpGet:
            path: /health
            port: 3000
            httpHeaders:
            - name: Custom-Header
              value: Awesome
          initialDelaySeconds: 3 # Número de segundos após o início do container para o liveness
          periodSeconds: 10 # Intervalo de tempo entre as verificações
          failureThreshold: 3 # Número de falhas pra considerar a aplicação não saudável
          successThreshold: 1 # Número de sucessos para zerar o failureThreshold (No liveness é 1)
          timeoutSeconds: 3 # Timeout da chamada
terminationGracePeriodSeconds: 30
---
apiVersion: v1
kind: Service
metadata:
  name: simulador-do-caos
spec:
  selector:
    app: simulador-do-caos
  type: NodePort
  ports:
  - port: 80
    targetPort: 3000
    name: http
    protocol: TCP
    nodePort: 30000
```

## Transcrição

**[00:00]** Vamos ver na prática agora como funciona o Liveness Probe. Antes eu vou fazer o seguinte, eu vou rodar uma aplicação sem ter nada definido de Liveness Probe e a gente vai quebrar aqui, vamos fazer uma bagunça na aplicação e ver o que vai rolar. Primeiro, eu quero te mostrar que eu estou rodando aqui um Cluster Kubernetes. Você pode rodar qualquer Cluster Kubernetes, não tem problema. E eu vou mostrar para você aqui o manifesto que eu vou usar. Esse manifesto é um manifesto bem simples que você já tá cansado de fazer eu tô utilizando aqui o simulador do caos na aplicação que simula aí alguns eventos caóticos que podem acontecer com uma aplicação aqui eu tenho o serviço e como eu tô usando o K3D eu fiz a configuração do Cephs fazendo Node Port, Port Bind e tal, que a gente já fez aqui algumas vezes, mas você pode ajustar aí dependendo do cluster Kubernetes que você está usando.

**[00:54]** Esse manifesto vai estar aí embaixo na plataforma, é só você copiar, colar e utilizar sem problema nenhum. Eu vou rodar ele aqui, k cubctl apply-f deployment vai tá rodando vou botar aqui um watch para gente ver esse cara quando ele vai terminar de rodar ou melhor de ser criado aqui para executar ele tá aqui ó em processo de criação está criando aqui o container vamos ver aqui o momento em que ele vai é iniciar ela já foi rapidinho agora se eu vir aqui e colocar local host 30 mil tá lá o nosso simulador do caos endpoint aqui ó barra health onde o health e ele retorna aqui ó um ok e um status code 200 então é aqui que eu vou verificar a saúde da minha aplicação então se eu vir aqui nesse momento e clicar aqui em quebrar a aplicação, o que vai acontecer?

**[02:06]** A minha aplicação vai continuar sendo executada, diferente aqui do encerrar a aplicação, ele vai continuar sendo executado, mas a partir desse momento ele vai começar a retornar erro para qualquer chamada que eu fizer. Então se eu clicar aqui agora, minha aplicação não está mais funcionando. Se eu vir aqui em Health Check, em health check não está funcionando se eu atualizar também não está funcionando aqui eu estou simulando uma aplicação que continua em execução mas parou de funcionar ou seja ela não está saudável então se eu viro aqui agora meu pod está rodando sem problema nenhum mas a minha aplicação tá fora se eu quiser recuperar a minha aplicação nesse momento que que eu vou ter que fazer eu vou ter que pegar aqui e executar cubicetl delete pod e executar aqui a exclusão do pod para que ele seja recriado por conta do réptica 7 e tudo mais então eu venho aqui vou botar aqui o watch de novo para a gente ver o bictl a pai menos f e a pai o bictl get pode não faz certo que dá certo aí ele vai deletar esse pode e depois ele vai criar outro no lugar e aí a minha aplicação em algum momento aqui vai voltar a funcionar mas não porque o kubernetes recuperou isso para mim foi porque eu fui lá manualmente e restar tem o pode ele vai fazer todo o processo de recriar e aí vai dar bom. Deixa eu executar aqui de novo.

**[03:46]** Agora sim. Está terminando aqui e agora está em execução o meu pod. Se eu atualizar, beleza. Está funcionando. Voltou tudo a funcionar. Só que eu quero que ele faça isso automaticamente. Quando a minha aplicação não estiver saudável, ele vai lá e recupere para mim, praticamente quando a minha aplicação não tiver saudável ele vai lá e recupere para mim restartando o container e aí que tá um ponto também é bem importante eu tive que deletar todo o pod quando eu defino o liveness probe ele vai restartar só o container então a recuperação é muito mais rápido porque eu tô indo pontualmente no container eu não tô deletando o pode então é muito mais eficiente então agora vamos fazer o seguinte vamos ver aqui na e vamos criar o livro nesse povo aqui no meu manifesto para isso eu tenho aqui o campo livre nesse probe certo eu disse para você que eu posso utilizar o Live Nesprop de três formas diferentes. Eu posso botar endpoint HTTP, eu posso definir porta TCP e eu posso também utilizar o exec para executar um comando.

**[04:52]** Aqui agora eu vou utilizar o HTTP GET, que é o endpoint HTTP. Eu vou utilizar aqui o meu health check. HTTP eu vou utilizar aqui é o meu health check então no HTTP get eu preciso colocar primeiro a porta certo a porta que eu vou utilizar para fazer a chamada no caso aqui eu vou utilizar a porta 3.000 ou família mas você não tá utilizando lá 30 mil aqui o serviço não é a porta 80, sim, mas o que acontece? Essa chamada aqui do Evenness Probe, ela é feita local host. Eu estou fazendo uma chamada local, que para o pod é uma chamada local, por mais que seja o Kubernetes que está executando. Ele vai levar em consideração aqui local host. Então, eu vou utilizar a porta 3 mil.

**[05:43]** E aqui eu vou definir o pep que no caso aqui é o health a fabrício mas eu poderia pegar ea raiz porque aí ele putz vai ver aqui não há o pep raiz vai retornar 200 e tal eu não poderia utilizar poderia mas não é o correto o correto é você implementar realmente um endpoint de health check porque porque nesse endpoint aqui você pode colocar várias verificações aqui no caso eu não fiz nada o meu código ele simplesmente vai lá e retorna 200 mas eu poderia verificar conexão com banco verificar conexão com meu serviço de cash enfim poderia colocar todas as regras nas verificações e regras necessárias para determinar que a minha aplicação tá saudável então é importante você tem um endpoint não pepe específico para isso certo então implementa vamos fazer corretamente que fazendo certo dá certo quando você faz errado da bosta né então aqui eu já tenho a configuração necessária dá para refinar aqui caso eu precise queira dá para botar aqui por exemplo um http header para especificar aqui um header customizado por exemplo com um token para validar que eu sou eu que o kubernetes está realmente querendo verificar para botar alguma autenticação algo do tipo e aí eu coloco aqui um token aleatório esse header aqui ou mais headers que você pode colocar mais de um eles vão ser enviados na requisição ali para o endpoint aqui para verificar a saúde.

**[07:26]** Então, é uma boa prática, inclusive, você colocar aqui um token, cadastrar o token, vai dar mais segurança para a sua aplicação. Mas, no caso aqui, não vai fazer diferença. Eu vou deixar aqui só para deixar aqui registrada a possibilidade, mas na prática aqui, nesse momento, não vai fazer muita diferença. Então, eu vou tirar aqui o watch vou executar probectl apply-f deployment ele vai fazer aqui a configuração e ele vai fazer agora o novo deploy do meu pod aqui agora atualizado com o Liveness Probe funcionando Deixa ele terminar aqui Tá aqui, ó Container Create Certo? E ele vai fazer aqui a minha verificação Deixa ele terminar E provavelmente tá rodando em outro nó Mas não tem problema Vamos ver Tá aqui, ó rodando agora vamos rodar aqui de novo tá beleza então minha aplicação já tá aqui ó funcionando agora vamos quebrar aqui a nossa aplicação tá aqui no watch deixa ele terminar aqui de aí tá terminando aqui o pós mas eu vou fazer o seguinte eu vou vou quebrar agora a aplicação.

**[08:46]** Olha lá. Agora a nossa aplicação não está mais funcionando. Vamos ver o que vai acontecer aqui. Eu vou botar aqui lado a lado. E olha lá. Está rodando. Aqui está rodando. Mas vamos ver o que vai rolar. Deixa eu maximizar aqui nesse momento para ficar melhor aqui da gente visualizar ele ainda tá rodando mas aqui ainda não tá funcionando mas vamos ver calma ele tem aí o tempo dele de verificação da saúde vai ter um momento de downtime vai mas ele vai verificar e vai fazer aqui automaticamente certo deixa ele terminar eu deixei ele fazer essa verificação melhor e aí ele vai dar um tempo aqui né verificando aconteceu deixa eu pegar mais uma água e vamos lá eu não vou cortar aqui o vídeo que eu quero que você veja esse delay mesmo aqui ó beleza ó é ele já acabou de fazer o primeiro restart aqui do container então eu viro aqui e na ele agora voltou a minha aplicação voltou a funcionar lá se eu vir aqui tá lá beleza funcionou só que cara foi um processo que demorou levou um tempo então esse tempo todo a minha aplicação ficou fora ele recuperou automaticamente recuperou mas eu tive esse tempo aí de indisponibilidade. É claro que é uma boa prática no seu dia a dia você ter mais de uma réplica rodando da sua aplicação.

**[10:31]** Porque caso aconteça isso, você tem uma outra réplica que está saudável, provavelmente, e vai conseguir continuar recebendo as requisições. E aí você não vai ter uma indisponibilidade total da sua aplicação a sua aplicação vai estar ali é 50% disponível porque uma réplica não vai estar funcionando mas dá pra gente refinar um pouquinho mais esse livre nesse clube se eu pegar aqui e executar um describe no nosso pod no caso que não precisei colocar o nome porque só tem um pode rodando mas se a gente olhar aqui no describe a gente consegue ver aqui ó o livre nesse configurado com aqui o endpoint no caso aqui a porta 3 mil na eo health check não é o endpoint de health nosso pé e olha que interessante e tem aqui algumas configurações, tem um delay, tem um timeout, tem um period second, tem aqui um success e tem um fail. diminuir esse tempo de verificação e aí eu consigo refinar essa sonda essa verificação que o kubernetes vai fazer da saúde da minha aplicação vamos dar uma otimizada aqui nisso a primeira coisa que eu posso alterar aqui no liveness para refinar essa verificação é definir o initial delay seconds certo esse cara é o número de segundos que eu

**[12:14]** vou esperar né para ele começar a fazer a verificação da saúde da minha aplicação ou seja depois que o container ele é inicializado eu vou esperar esse período aqui para começar a verificar a saúde da minha aplicação então botar aqui ó 5 segundos o momento em que começar que rolar o start do meu container eu vou esperar 5 segundos para verificar a saúde da minha aplicação certo então beleza eu vou definindo aqui o initial delay seconds eu posso colocar também o period seconds que é o intervalo de tempo que eu vou dar entre uma verificação e outra ou seja eu vou verificar a saúde da minha aplicação definir aqui 10 segundos ele vai dar esse intervalo de 10 segundos entre uma verificação e outra verificou 10 segundos verifica de novo 10 segundos verifica de novo e por aí vai certo então é importante colocar aqui o período certo quanto mais é longo você colocar aqui maior vai ser o intervalo de verificação e provavelmente vai ser um intervalo maior para recuperar a sua aplicação caso tenha um problema.

**[13:35]** Mas, se você colocar um período muito pequeno, você pode acabar sobrecarregando a aplicação. Porque querendo ou não, tá aí chamando o endpoint isso tem um processamento mínimo que seja mas caso você faça algumas verificações a mais nesse endpoint pode onerar e pode custar para sua aplicação então coloca aqui sabiamente esse period seconds aqui no caso vou botar 10 porque não tem processamento nenhum ali e é realmente um exemplo certo depois disso eu tenho o fail opa eu tenho aqui ó o fail é cara eu não vou saber falar isso aqui tal mas é sei lá fail dash hold dash hold sei lá, fame das hold, das show, sei lá, enfim.

**[14:27]** A minha pronúncia de inglês é péssima. Mas esse cara aqui, o que ele vai fazer? Ele vai definir aqui uma tolerância a falhas. Porque pode acontecer de eu ter um falso negativo. Onde a minha aplicação recebe um erro, um status de erro, mas na verdade a minha aplicação está funcionando. Então, o que pode acontecer aqui? Eu posso acabar restartando a minha aplicação, mas na verdade foi só uma indisponibilidade momentânea e a minha aplicação na verdade estava funcionando e eu perdi ali eficiência no meu ambiente porque eu restartei o container de forma desnecessária.

**[15:15]** Então, aqui é interessante algumas vezes você colocar uma tolerância à falha. Aí, digamos que eu coloquei aqui três. O que vai acontecer eu vou ter que receber três status de erro consecutivos pra considerar que realmente a minha aplicação deu problema isso é bom por conta do falso negativo mas isso aumenta ainda mais é o tempo para restartar o container caso realmente tenha falha. Por quê? Se eu botei aqui um period second de 10 segundos, e ele precisa falhar 3 vezes consecutivas para poder realmente restartar o container, o que vai acontecer? Eu vou passar aqui 10 segundos, aí ele vai tentar de novo.

**[16:03]** Digamos que aqui deu negativo aqui chegou e deu negativo deu erro, vou botar aqui erro certo? ele vai botar mais 10 segundos aí vai vir aqui, erro opa erro, e aí mais 10 segundos, erro e aí sim ele vai restartar então ele vai levar aqui, ó, pelo menos 30 segundos para restartar o meu container. Se aqui, nesse meio tempo, vir aqui e der um sucesso, né, esse cara aqui, ele zera. agora aí vai ter que ter aqui mais três de erro para realmente ir lá e restartar certo esse conceito é muito importante eu tô realmente detalhando aqui cada um deles porque eu quero que você entenda exatamente o que que o liveness probe, certo? Então, aqui eu posso definir o failure e aqui no caso eu vou botar um para ser mais rápido, mas aí cada caso é um caso, certo?

**[17:14]** Eu posso definir aqui também o success, certo? Que é a quantidade de sucessos consecutivos que eu preciso ter para zerar aqui o número de falhas então por exemplo novamente eu colocar aqui chamei 10 segundos ele é 1 ele já zera e aí eu tenho que ter ali a quantidade de erros na definidos aqui no fail para ele considerar que realmente falhou mas se eu por exemplo colocar aqui dois e aqui por exemplo três que que vai acontecer é esse sucesso aqui ele não vai zerar esse erro ele só vai zerar caso aqui seja sucesso novamente então a combinação aqui vai ajudar você com o falso positivo eo falso negativo na onde eu tenho aí uma instabilidade momentânea e preciso reiniciar ou não.

**[18:32]** Por padrão, aqui, quando você está trabalhando com o Evenness, o Success tem que ser 1. Ele não funciona se for diferente de 1. Você tem que sempre colocar o Success Dress Holds. Enfim, meu inglês perfeito aqui. Você tem que botar o 1 no Leaviness. Ele vai funcionar melhor. Você vai mudar o Success no Readiness ou no Startup. A gente vai ver depois esse cara com mais detalhes, certo? Então, o Success, aqui no caso do Redness, sempre um. Você pode até nem colocar aqui, mas eu vou colocar para ficar aqui. E eu tenho também o Timeout Seconds, certo?

**[19:20]** O Timeout Seconds é o tempo que eu tenho de tolerância para ele responder, para me dar um retorno aqui no endpoint não é o time out ali da minha requisição então aqui eu posso botar 10 só não faz muito sentido né você colocar 10 aqui com o periodo seconds 10 então normalmente você coloca um valor menor, vou colocar aqui 3, certo? E eu tenho também aqui o termination grace period seconds, que é o tempo em segundos que eu vou deixar aqui a minha aplicação ser encerrada para restartar o container. Mas a gente vai falar mais sobre esse cara depois. E quando a gente falar sobre o ciclo de vida do pod A gente vai falar mais sobre ele Eu não vou entrar aqui em detalhes não Então, beleza Agora, deixa eu só ver se eu refinei aqui legal Ah, o failure eu tinha botado 3 Vou botar aqui 1 para ele ir mais rápido Aqui o period Eu vou botar 5 para ele ir mais rápido também E agora a gente vai atualizar esse cara kubectl apply-f deploy e aí eu atualizo aqui certo ele vai começar aqui a configurar de novo novo watch a cubicetl get pod a lá ele começou a terminar que no caso já está rodando foi rapidinho né aqui rapidinho beleza então agora vamos fazer o seguinte eu vou atualizar atualizei aqui e agora

**[21:02]** eu vou quebrar a aplicação de novo ea a gente vai ver aqui quanto tempo ele vai levar. Você vai ver que vai levar muito menos tempo do que foi na primeira vez. Porque eu refinei aqui o período de verificação e agora ele vai ter um período mais curto. Vamos ver ali. Ele vai levar esse tempo. Novamente, não vai ser imediato. Então é importante você ter ali réplicas da sua aplicação rodando. Para você garantir a disponibilidade. Mas ali, foi muito mais rápido do que tinha sido antes. Se a gente verificar aqui. Deixa eu voltar cubi ctr describe pode botar aqui o nome aqui ó vamos lá ó no livre nesse aqui ó ele tem um delei agora de 5 segundos e foi que eu especifiquei aqui ó o nicho dele e séculos se você olhar o time out agora tá três o periódico tá cinco o sucesso tá um que era o padrão e o feio agora ele ao invés de ser três que era o padrão ele agora tá como um então eu consigo diminuir ali a janela de indisponibilidade desse pod. Novamente, cara, cria ali uma réplica da sua aplicação pra você não ficar ali totalmente indisponível.

**[22:34]** Porque você vai ter sim ali um período de indisponibilidade por menor que seja, caso só tenha uma réplica. E aqui, nos eventos do Describe, ele me dá aqui a quantidade de vezes que eu executei e restartou o meu container certo então aqui ele vai te dar todas essas informações então é assim que eu trabalho com o liveness probe com o endpoint http com a chamada HTTP. Agora vamos ver aqui as duas outras formas que é via TCP e via ESEC.

---

← [Liveness Probes - Introdução](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a06-liveness-probes-introducao.md) · [Liveness Probes - EXEC](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a08-liveness-probes-exec.md) →
