---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Apache Kafka"
modulo: "Desenvolvendo produtor e consumidor"
aula: 9
titulo: "Trabalhando com keys"
duracao: "06:28"
status: transcrita
conteudo_id: 7210
video_id: "b3384dce-8ec8-4b2c-998c-6cdf21e0f884"
temas: []
---

# Trabalhando com keys

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Apache Kafka](../f327-apache-kafka.md) › [Desenvolvendo produtor e consumidor](f327-m03-desenvolvendo-produtor-e-consumidor.md)

← [Parâmetros importantes](../m03-desenvolvendo-produtor-e-consumidor/f327-m03-a08-parametros-importantes.md) · [Consumindo mensagens](../m03-desenvolvendo-produtor-e-consumidor/f327-m03-a10-consumindo-mensagens.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? E agora para a gente finalizar com chave de ouro essa parte de produção de mensagens eu quero simplesmente mostrar algo que eu não mostrei ainda aqui e que é importante pra gente ligar, que é aquele detalhe da key, ou seja, quando eu vou mandar uma mensagem e se essa mensagem tiver sem key, o que vai acontecer? Cada hora essa mensagem vai cair em uma parte só. Então vamos analisar nesse momento aqui quando a gente está trabalhando. Então o que acontece? Se você olhar aqui, a nossa key está em branco e eu vou mandar essa mensagem. Então vamos dar uma... prestar um pouco atenção no que está acontecendo aqui pra gente. Deixa eu apagar esse wizard aqui pra não ficar...

**[00:54]** Vou dar um enter. Vou colocar aqui dois segundos. Vou colocar aqui dois segundos. Vamos lá. Bom, foi o error, não tem problema. Se você olhar aqui, essa mensagem que a gente enviou agora, ela foi parar na partição 1. Vou reenviar uma mensagem. Foi na partição 1. Mandar outra mensagem. Foi pra partição 2. Mandar outra mensagem. Foi pra partição 0. Então se você perceber, cada hora a mensagem está caindo em uma partição diferente. E o que acontece? Quando essas mensagens estão caindo em partições diferentes, eu não consigo garantir a ordem de leitura. Por quê?

**[01:47]** Porque eu posso ter diversos consumidores. Cada consumidor está lendo uma partição diferente, então pode ser que a gente tenha aquele exemplo que eu dei pra vocês. Eu vou fazer uma transação e eu tento processar o estorno antes de eu fazer a transferência. E daí a gente vai ter um grande problema aí. Então, quando eu quero que as minhas mensagens caiam sempre exatamente na mesma partição, eu vou precisar passar uma key. E essa key vai garantir que toda vez que eu mandar uma mensagem, todas as mensagens vão cair nessa mesma partição. Então vamos mudar aqui. Eu vou passar aqui pra gente a key chamada de transferência, por exemplo.

**[02:38]** E a mensagem é transferiu. Show? Então o que vai acontecer? Eu vou rodar agora aqui. E foi aqui. Mensagem enviada para a partição 2. Como a gente vai manter sempre agora essa mesma key, todas as mensagens, sem exceção, elas têm que ser encaminhadas agora somente para a partição 2. Ela não pode cair em momento algum na partição 0 ou na partição 1. Porque senão a gente vai ter aquele problema de ordem nas mensagens. Então vamos lá, vamos rodar essa parada.

**[03:24]** Vamos rodar. Os meus dois segundos aqui não estão sendo o suficientes aqui para o meu flush. Às vezes a mensagem está demorando mais. Deixa eu colocar aqui só para garantir. Aqui ó, partição 2. Partição 2. Partição 2. Partição 2. Pode ver que a minha mensagem sempre vai cair agora nessa minha partição 2. E aqui é o tempo do delivery report mesmo, galera. Ele está rodando de forma assíncrona. Se eu quisesse evitar qualquer tipo desse tipo de problema, eu poderia tirar o gol aqui da frente para ficar garantindo que a gente sempre vai ver o delivery report. Se eu colocar aqui ó, partição 2. Partição 2.

**[04:24]** Vai ver que sempre vai cair na partição 2. Ele está travando aqui sempre o meu terminal, por isso que eu estou dando o CTRL-C. Exatamente porque ele fica naquele loop infinito. E como a gente não tem outras transações para rodar aqui embaixo, eu só estava dando um flush daquela forma, às vezes a gente vai ter esse problema. Então por isso que eu tirei aquela parte ali pra gente. Show de bola? Então sempre está mandando para a mesma partição. Vamos fazer um teste agora e mudar aqui para a transferência 2. Vamos ver qual partição que ele vai cair agora. Caiu para a partição 0. Então agora se eu rodar, sempre vai ter que cair na partição 0. Sem exceção. Por quê? Porque aqui é a mesma. E quando aqui é a mesma, ela tem que ser enviada sempre para a mesma partição. Show de bola? Então aqui eu quero deixar muito claro pra vocês. Usou a mesma aqui, vai cair sempre na mesma partição. O delivery report, nesse caso aqui eu deixei sincrono. Sincrono por quê? Porque eu queria esperar realmente a mensagem ser entregue e eu receber o retorno. Muitas vezes isso pode demorar um pouquinho mais. Ainda mais quando a gente está trabalhando com indepotência, às vezes também porque a gente está utilizando o QI. Então pode ser que o Gol lesse todo o processamento, a gente não desse tempo de imprimir o resultado e a gente tivesse esse problema. Então por isso que eu tirei o Gol da frente. Na prática, galera, isso aqui roda de forma assíncrona. Fechadíssimo?

**[06:04]** Estamos fechados, meu povo? Então no nosso próximo vídeo a gente vai iniciar uma nova etapa aqui, que é o que? Consumir essas nossas mensagens utilizando o Kafka, mas através de programação, sem ser através do console aqui do Kafka. Show de bola? Um grande abraço e é isso aí.

---

← [Parâmetros importantes](../m03-desenvolvendo-produtor-e-consumidor/f327-m03-a08-parametros-importantes.md) · [Consumindo mensagens](../m03-desenvolvendo-produtor-e-consumidor/f327-m03-a10-consumindo-mensagens.md) →
