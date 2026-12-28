---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Observabilidade"
modulo: "Prometheus"
aula: 20
titulo: "Ativando novo target no Prometheus"
duracao: "04:39"
status: transcrita
conteudo_id: 7174
video_id: "72a64305-e823-4525-8e8c-7989cc4880c3"
temas: []
---

# Ativando novo target no Prometheus

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Observabilidade](../f309-observabilidade.md) › [Prometheus](f309-m03-prometheus.md)

← [Criando histogram](../m03-prometheus/f309-m03-a19-criando-histogram.md) · [Criando dashboard usando Gauge](../m03-prometheus/f309-m03-a21-criando-dashboard-usando-gauge.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No nosso vídeo anterior a gente criou as nossas métricas e tudo mais, mas agora chegou a hora de pedir para o Prometheus acessar a nossa aplicação e pegar e coletar todas essas nossas métricas. Então vamos ver e vamos botar essa parada para fazer agora aqui. Então vamos lá. Primeira coisa que eu vou fazer vai ser abrir o arquivo aqui do Prometheus, vou copiar, é o prometheus.yml, vou copiar esse camarada aqui, mais uma métrica que a gente tem e vou colar. Eu vou trocar esse cara aqui de Go, eu vou trocar esse cara aqui para Go app a cada 5 segundos e esse cara que vai buscar no nosso container app, que é a porta 81, 81 aqui pra gente. Legal? Então eu acho que é isso aqui, no final das contas eu acho que, se não me engano, isso aqui era um pouquinho embaixo do T, mas tá tudo em ordem. Vamos ver se esse target aqui era aqui embaixo, vamos deixar igualzinho como tá dos outros caras aqui. Bom pessoal, então vamos fazer o seguinte agora, eu vou dar um docker compose, restart Prometheus, vamos ver se ele vai reiniciar pegando esses novos targets que a gente acabou de colocar. Então em tese ele reiniciou, ok? E somente se você não lembra o endpoint do Prometheus é 9090. Legal? Então o que eu vou fazer, eu vou acessar aqui, localhost 2.9090, vamos entrar na administração do

**[01:44]** Prometheus, vou diminuir um pouquinho o zoom aqui, vamos aqui em status, targets e agora a gente tem o CADvisor e o Go app. E o Go app aqui está up, aqui no final das contas. Olha só que maneiro, galera! Então quer dizer que a partir de agora a gente já consegue fazer com que o Prometheus esteja pegando as nossas informações. Então isso aí eu acho que é uma das coisas mais bacanas. Tanto que se a gente for em Graph agora aqui e eu colocar Go app, olha só que maneiro, online users. Posso colocar aqui e eu consigo ver quantos online users estão rolando. A cada 5 segundos ele pega uma nova informação, então provavelmente já mudou ali de novo essa parte aqui, o curso full cycle e a instância ele pega automaticamente aqui o job também, que está fazendo isso. Mas a gente já consegue ter as nossas informações, da mesma forma que a gente tem aqui o Go HTTP requests total, que a gente tem até nesse momento 22 requests rodando aqui pra gente.

**[02:58]** Legal? Agora uma coisa que a gente vai fazer agora aqui, para fazer um teste que a gente não fez até agora, tá? Que é o seguinte, eu vou chegar aqui no nosso programa em Go e vou botar ele offline, tá? Então acabei de interromper o programa aqui pra gente. Vamos agora aqui em status, targets e olha só o que já apareceu aqui pra mim, que o serviço está down, legal? Então eu consigo ver já essa informação que o meu serviço está down. Vamos subir de novo o nosso serviço, está de pé, deixa eu atualizar aqui. Prontinho, ele já percebeu que o meu serviço está de pé. E agora conforme eu vou navegando aqui eu já consigo pegar todas aquelas informações, Go app, request duration, request duration bucket e tudo mais, o count.

**[03:57]** Ah, acho que não deu tempo de ele pegar nenhuma informação ainda, vamos ajudar ele. Vamos ajudar, vamos fazer uns acessos aqui, pra métrica do nosso programa, porque elas foram resetadas, né? Ó, já pegou agora aqui pra gente. Maravilha meu povo! Então tá aqui o Prometheus pegando a nossa informação. Show? Espero que você tenha gostado em tudo que você viu aqui sobre Prometheus, tá? É uma ferramenta absurdamente top e a gente vê aí nos próximos vídeos.

---

← [Criando histogram](../m03-prometheus/f309-m03-a19-criando-histogram.md) · [Criando dashboard usando Gauge](../m03-prometheus/f309-m03-a21-criando-dashboard-usando-gauge.md) →
