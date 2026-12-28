---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Kubernetes"
modulo: "Metrics e escala"
aula: 3
titulo: "Teste de stress nos pods"
duracao: "04:28"
status: transcrita
conteudo_id: 17821
video_id: "c9d209ad-4602-40ae-a5db-cee18500b6fb"
temas: []
---

# Teste de stress nos pods

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Kubernetes](../f423-kubernetes.md) › [Metrics e escala](f423-m04-metrics-e-escala.md)

← [Criando HPA](../m04-metrics-e-escala/f423-m04-a02-criando-hpa.md) · [Criando e usando ConfigMaps](../m05-configmap-e-secrets/f423-m05-a01-criando-e-usando-configmaps.md) →

## Transcrição

**[00:00]** Agora eu vou usar um teste de carga aqui só para a gente ver o nosso HPA sendo acionado, ou seja, ele acontecendo, aumentando os nossos pods de acordo que vai chegando mais requisições neles. Uma das formas, como eu já disse, é utilizando ferramentas, tem uma ferramenta chamada Vegeta, ela é muito boa, e ela é uma ferramenta feita em Go, você consegue fazer um teste de carga nela e é muito legal. O K6 também é muito popular, mas aqui eu vou usar de uma forma mais simples, eu vou simplesmente subir um container do... do Kubernetes com este comando aqui, vou subir esse container chamado load generator com essa imagem e já vou estar dentro dele. Vamos aguardar aqui.

**[00:48]** Beleza? Eu estou dentro já desse nosso container, ou seja, desse pod. Então você dá um comando e você delega esse pod aqui, você vai ver que tem o nosso load generator e eu vou utilizar esse carinha para fazer essas execuções. Vou fazer aqui um while com um loop infinito, então você pode pegar isso aqui. Vamos fazer um while com loop infinito para dentro do nosso service. Por que eu estou fazendo para dentro do nosso service? Simulando a reação, manda diretamente para dentro dele, por exemplo, port forward, port forward pode cair. Então internamente, como todos estão dentro da mesma rede, eu consigo acessar o nosso pod do service e o service vai distribuir a carga entre os nossos pods. Então eu vou rodar isso aqui e vai ficar rodando isso aqui de forma infinita. O que ele está indo, eu só fiz uma coisa errada. Deixa eu dar um ctrl c aqui.

**[01:36]** Deixa eu colocar de novo o nosso comando. O que eu errei? Eu estou mandando a requisição para a porta 3000. Aqui não é porta 3000. Deixa eu colar aqui. Aqui a porta, se eu olhar aqui o nosso service, ele está expondo a porta 80 e manda para a porta 3000. Ok, 80. Eu nem preciso passar, já que é 80. Mas eu vou deixar aqui bem explícito, só para ficar claro. Se eventualmente você rodou na outra porta. Deixa eu dar um CTRL C aqui. Olha lá, está mandando requisições. Tá aqui nossos pods, se você quiser ver o HPA, vou colocar o comando do lado aqui, ó. Up, até o getHPA. Pode ver que aumentou um pouco aqui, na realidade tá bem pouco ainda, a quantidade de recusões, por mais que ele esteja rodando aqui, ainda tá pouco, porque é uma aplicação que ela não, por si só, ela não faz muita coisa, ela só devolve o endpoint. Então, para atingir o nosso target, ele está bem difícil.

**[02:35]** Deixa eu abrir aqui do lado, vou usar o getHPA, veja que tem, ó, atingiu aqui, ó. Veja que o nosso CPU já chegou. Então ele vai colocar mais réplicas. Agora basta simplesmente aguardar que ele vai colocar mais. Está criando mais pods aqui. Veja que está criando mais pods. Vai criar até 10 pods para atender esse total de requisições aqui. Por mais que ele simplesmente devolve um OK nas nossas rotas que estão batendo. Estava utilizando muito recurso computacional. Porque é muita requisição que estou mandando para lá. Estou em um loop infinito. Veja aqui. Veja aqui o nosso HPA. E já atingiu aqui o nosso 10. E olha que eu estou utilizando muito recurso computacional. Ela está dando um trolling justamente no meu CPU, porque eu estou utilizando muito. Muito mesmo.

**[03:21]** Mas se eu tivesse colocado mais recursos aqui, ele atinge mais. Então aqui eu posso dar um Ctrl+C para matar esse cara. Aqui basta simplesmente aguardar. Daqui a pouco... Olha aí, já começou a diminuir. Daqui a pouco vai voltar ao normal e ele vai começar a remover a quantidade de réplicas. Então ele vai passar aqui novamente para 3. Aos poucos ele vai matando um pod a pod. Mas perceba aqui que os nossos pods estão rodando aqui. Se você quiser ver o total de memória CPU, kubectl, top, pods. E a gente vê que o total de memória CPU que está utilizando em cada um. Beleza, então a gente conseguiu usar o nosso teste de carga e viu que o nosso HPA realmente está funcionando. Então conforme vai chegando mais requisições nele, então se a gente mandar uma porrada de requisições para o nosso load balancer, o load balancer distribui as requisições entre os nossos pods, o uso de CPU subiu, e o que ele fez então nesse caso?

**[04:10]** Curou mais pods para entender que a requisição no nosso limite era apenas 10 pods. Logo ele não aguentou a porrada e provavelmente em algum momento nosso sistema da VSCO está indisponível. Então veja que ele já baixou bastante e daqui a pouco ele começa a baixar aqui a quantidade de réplicas. O que basta simplesmente é guardar.

---

← [Criando HPA](../m04-metrics-e-escala/f423-m04-a02-criando-hpa.md) · [Criando e usando ConfigMaps](../m05-configmap-e-secrets/f423-m05-a01-criando-e-usando-configmaps.md) →
