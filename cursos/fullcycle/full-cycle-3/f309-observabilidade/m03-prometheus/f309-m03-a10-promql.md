---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Observabilidade"
modulo: "Prometheus"
aula: 10
titulo: "PromQL"
duracao: "05:04"
status: transcrita
conteudo_id: 7160
video_id: "b6b6c2b3-e0c4-4193-866d-0cbcf49d9265"
temas: []
---

# PromQL

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Observabilidade](../f309-observabilidade.md) › [Prometheus](f309-m03-prometheus.md)

← [Tipos de métricas](../m03-prometheus/f309-m03-a09-tipos-de-metricas.md) · [Tour no prometheus.io](../m03-prometheus/f309-m03-a11-tour-no-prometheus-io.md) →

## Transcrição

**[00:00]** Olá, pessoal, tudo bem? E agora, para meio que fechar com chave de ouro essa nossa parte mais teórica sobre o Prometheus, o que que a gente vai fazer? A gente vai falar sobre um camarada chamado de Promkiwel. O que que significa isso, Wesley? Promkiwel, que nome estranho. Isso aí existe mesmo? Você não tá de conversinha comigo? Na realidade, sim, esse camarada existe, deixa eu botar aqui, e o Promkiwel basicamente significa Prometheus Query Language. É o próprio SQL do Prometheus. Então, todas as vezes, uma vez que essas informações já estejam ali no Prometheus, o que que a gente vai precisar fazer? A gente vai precisar consultar essas informações. E para isso existe a própria linguagem do Prometheus. É muito interessante que, uma vez que você entenda de forma mais básica essa linguagem, ela é muito explícita. Então, quando você olha ali para ela o que que tá acontecendo, você já entende o que tá acontecendo. Uma coisa que eu, particularmente, não gosto muito é que a documentação dela é muito fraca quando você vai olhar no site. Então, muitas vezes você precisa de uma informação e você não sabe como buscar e você gasta muito tempo procurando. Essa, pelo menos até o momento que eu estou gravando esse vídeo, essa é a minha opinião. Outras pessoas podem discordar, tá tudo ok. Mas, é importante você saber que esse cara existe, é o seu principal meio de comunicação com Prometheus.

**[01:43]** Então, por exemplo, vamos imaginar que eu estou guardando a quantidade total de HTTP requests. Então, eu coloco HTTP requests total e ele vai trazer o total para mim. Então, olha só que bacana, é bem simples. Mas, vamos imaginar que eu quero começar a melhorar isso. Então, eu posso colocar um rate de HTTP requests total nos últimos cinco minutos. Então, o que ele vai fazer? Quando a gente coloca um rate, o que ele vai fazer? Ele vai ver, baseado naquele espaço de tempo, qual que é a taxa de requests nos cinco minutos. Então, essa que é a ideia principal de como esse cara funciona. Então, essa é a sintaxe bem bacana.

**[02:28]** Wesley, como que você aprende isso da melhor forma? Você vai ver que existem muitos dashboards que a gente acaba trabalhando com Prometheus e que eles têm autocomplete muito bacana, como o Grafana. E uma coisa bem legal é que, como existem muitos dashboards prontos, às vezes você quer uma informação parecida com daquela forma, você consegue acessar aquele dashboard, aquela visualização, você consegue também consultar como aquela query foi realizada e daí você vai aprendendo com isso. Basicamente, a gente faz muito isso com SQL também. Pelo menos eu fazia. Então, eu trabalho muito dessa forma, obviamente, sem documentação. Dá para ter realmente um básico ali com a documentação, mas o que eu reclamo, às vezes, um pouco, é que quando você precisa de algumas coisas muito específicas, eu já sofri um pouquinho, mas faz parte do jogo.

**[03:25]** Legal? Isso aqui é um outro tipo de consulta, por exemplo, eu quero pegar o total de HTTP requests, onde o status é diferente de qualquer coisa que comece com 4, ou seja, ele vai pegar somente as requisições e os erros provavelmente são diferentes de erros 400, como 4 são de 4, por exemplo. Então, a gente consegue já perceber como que as coisas funcionam. E eu poderia colocar o rate ali. Então, eu quero pegar um rate nos últimos 5 minutos da quantidade total de HTTP requests, onde os status são diferentes de que comecem com 400. Legal? 400, não. 400, 4 asterisco ali, basicamente. Então, já dá para perceber como que funciona o jeitão desses caras. Show de bola, meu povo! Então, essa era uma teoria bem básica que eu queria passar para vocês. Eu sei que deram alguns vídeos aqui, mas é importante você ter esse fundamento. Tem muita gente que gosta de sair já mostrando, explicando e tudo mais. Eu gosto de dar um pouco mais de fundamento antes de eu sair mexendo, para que as coisas comecem a fazer mais sentido ali na sua cabeça. Cada um com a sua didática, o importante no final das contas é todo mundo conseguir aprender. E eu espero que você tenha conseguido pegar bastante conhecimento de forma geral sobre essa ideia basicona do Prometheus.

**[04:55]** Daqui para frente, a gente já vai começar a fazer coisas um pouco mais mão na massa. Maravilha? Então, um grande abraço, tudo de bom e vamos ativar!

---

← [Tipos de métricas](../m03-prometheus/f309-m03-a09-tipos-de-metricas.md) · [Tour no prometheus.io](../m03-prometheus/f309-m03-a11-tour-no-prometheus-io.md) →
