---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Observabilidade"
modulo: "Prometheus"
aula: 22
titulo: "Adicionando painel Counter"
duracao: "03:26"
status: transcrita
conteudo_id: 7176
video_id: "d606d2d6-db2c-4902-80b8-9b08c16d64d0"
temas: []
---

# Adicionando painel Counter

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Observabilidade](../f309-observabilidade.md) › [Prometheus](f309-m03-prometheus.md)

← [Criando dashboard usando Gauge](../m03-prometheus/f309-m03-a21-criando-dashboard-usando-gauge.md) · [Painel com Histogram](../m03-prometheus/f309-m03-a23-painel-com-histogram.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No nosso vídeo anterior a gente conseguiu gerar aqui esse nosso dashboard, com a quantidade de usuários online. Agora, uma das coisas que a gente vai fazer e que vai nos ajudar bastante é em relação a conseguir pegar as informações do total de requisições, que pelo jeito você já deve se ligar, que deve ser bem simples, e depois pegar as informações do Instagram, porque ele não é do Instagram, é do Instagram do Prometheus, que aí tem informação um pouco diferente porque a gente tem o rate e qualquer coisa desse tipo. Então vamos fazer o seguinte, vamos adicionar o nosso painel aqui e esse nosso painel eu já vou chamar ele de total de requests. Vou selecionar aqui uma informação que chama stats e eu vou colocar agora aqui pra gente o total HTTP request total request total aqui pra gente. Esse cara aqui, prontinho, ele está trazendo aqui pra gente. Wesley, o que é isso? Provavelmente essas paradas aqui que ele vai descendo e tudo mais, é quando esse cara, deixa eu colocar nos últimos 15 minutos aqui, é quando a gente desliga o nosso Prometheus, o nosso Prometheus não, a nossa aplicação Timberland, aí ele para de pegar essas

**[01:42]** informações e começa a recontagem aqui pra gente, quando ele não conseguiu trabalhar. De forma de ou de outra, ele está dando aqui, fixing add rate, mas eu não quero que ele trabalhe com rate dessa forma aqui não, não quero que ele pegue rate nos últimos 5 minutos, eu quero tirar esse cara aqui, ele é só um contador deixa eu tirar quero que esse cara fique dessa forma aqui pra gente. E o meu grafana bugou deixa eu colocar novamente aqui, HTTP requests total e ele parou de responder. Vou adicionar uma nova query aqui, HTTP requests total quero só dessa forma mesmo aqui pra gente conseguir trabalhar. Show de bola?

**[02:52]** Então vou adicionar aqui, vou dar um apply nesse cara e vou jogar, vou diminuir esse cara aqui pra gente. Vou botar um cara do lado do outro, bonitão, e tá aqui galera, mais um dashboard mais uma visualização que a gente pode ter. Agora a última visualização que a gente vai fazer no final das contas, vai ser o do Instagram, legal? Então vamos ver isso no próximo vídeo, vamos nessa!

---

← [Criando dashboard usando Gauge](../m03-prometheus/f309-m03-a21-criando-dashboard-usando-gauge.md) · [Painel com Histogram](../m03-prometheus/f309-m03-a23-painel-com-histogram.md) →
