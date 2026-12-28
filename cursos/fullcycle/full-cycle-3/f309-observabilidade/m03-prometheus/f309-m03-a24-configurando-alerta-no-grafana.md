---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Observabilidade"
modulo: "Prometheus"
aula: 24
titulo: "Configurando alerta no Grafana"
duracao: "04:39"
status: transcrita
conteudo_id: 7178
video_id: "992898be-3cdc-4283-929e-1af51819e822"
temas: []
---

# Configurando alerta no Grafana

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Observabilidade](../f309-observabilidade.md) › [Prometheus](f309-m03-prometheus.md)

← [Painel com Histogram](../m03-prometheus/f309-m03-a23-painel-com-histogram.md) · [Disparando alarmes](../m03-prometheus/f309-m03-a25-disparando-alarmes.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No vídeo anterior a gente conseguiu botar as coisas para rodar. O grande ponto é, como que a gente poderia monitorar e ser avisado automaticamente pelo Grafana, por exemplo, quando um valor está acima ou abaixo do que a gente gostaria? Ou seja, baseado numa métrica a gente consegue ter uma informação. E a gente vai fazer isso agora utilizando o sistema de aletas do próprio Grafana. Vamos nessa? Então, bora lá. Seguinte meu povo, estou aqui no Grafana e se você olhar aqui, tem uma parte de uma parte de alerta. Quando eu vou aqui em alerta, eu vou aqui em Notification Channels e você vai perceber agora aqui, que eu posso adicionar um canal de alerta.

**[00:48]** Esse canal pode ser um e-mail, onde eu tenho que passar as informações, se não me engano, de FTP e coisas desse tipo, ou qualquer coisa desse tipo, se não me engano. Mas eu quero mostrar uma forma aqui pra você e fazer a configuração aqui na frente de vocês, que é pelo Telegram. Então, vou clicar aqui no Telegram e ele vai falar o seguinte, eu vou falar que o nome do meu Notification é Telegram também. Telegram Full Cycle. E aqui ele vai pedir pra gente gerar um Bot API Token aqui. Legal? Como que eu faço isso Wesley? Eu não sei gerar um Bot API Token. Então, aqui vai ser o seguinte, você vai nesse cara aqui chamado de Bot Father e você vai criar um cara aqui pra você. Legal?

**[01:38]** Quando você criar esse cara, que vai ser esse aqui é o nome do nosso Bot que eu acabei de criar, o que acontece? Você vai receber esse token aqui. Ok? Então, vou copiar esse token e vou colar aqui. Outra coisa que ele vai precisar é o Chat ID, ou seja, o local onde a gente vai receber a mensagem. Então, o que vai acontecer? Quando você clicar aqui no nome do seu Bot, ele vai cair aqui na tela do seu Bot normal. E o que você pode fazer? Você pode dar um Hi aqui e etc, e gerar uma conversa. E a partir dessa conversa a gente vai ter o Chat ID. Como que eu consigo saber o ID do Chat? Através de uma API do Telegram.

**[02:24]** Então, o que acontece? Se você acessar aqui, API.telegram.org Bot alguma coisa, já vou colocar aqui escrito aqui pra vocês, que vai ficar um pouco mais fácil de você ver, mas deixa eu até colocar aqui pra ficar melhor pra você conseguir enxergar. Eu vou colocar esse cara aqui. Olha como é que é a API. Aqui, basicamente, é o ID daquele Bot que a gente recebeu. Então, aqui é o ID do Bot. Então, vai começar com Bot mais o seu ID. Pegar o api.telegram.org Bot, o ID do Bot, barra GetUpdates. Então, quando você acessar esse cara, você vai ter acesso ao JSON. Nesse JSON aqui a gente vai ter o que?

**[03:17]** O Chat ID. E com esse Chat ID, no final das contas, o que vai acontecer? A gente vai conseguir bater um papo. Então, eu vou copiar aqui, vou chegar aqui no meu grafana, e vou colocar o meu Chat ID pra eu trabalhar. E agora, vou deixar ele como um alerta padrão, vou fazer um teste, vamos ver se essa parada funciona aqui. Então, teste. Test Notification Sent. E agora, eu vou aqui, e olha só o que eu acabei de receber aqui no meu Telegram. Test Notification, aqui pra mim. Então, a gente conseguiu receber esse teste.

**[04:05]** Isso quer dizer que o nosso alerta está configurado. E daqui pra frente, o que a gente vai fazer? A gente vai configurar o nosso sistema, o nosso dashboard, baseado em algum valor, que quando esse valor mudar, o que vai acontecer? O alerta vai ser enviado aqui pra gente. Show de bola? Então, é isso aí que a gente vai fazer. Bacana? Então, vamos que vamos, e até o nosso próximo vídeo. Tô aqui com o meu alerta configurado já no Telegram.

---

← [Painel com Histogram](../m03-prometheus/f309-m03-a23-painel-com-histogram.md) · [Disparando alarmes](../m03-prometheus/f309-m03-a25-disparando-alarmes.md) →
