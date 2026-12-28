---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Observabilidade"
modulo: "Elastic Stack"
aula: 11
titulo: "Configurando APM"
duracao: "05:35"
status: transcrita
conteudo_id: 7130
video_id: "9adf7276-99dc-4b96-8300-374970bb5d39"
temas: []
---

# Configurando APM

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Observabilidade](../f309-observabilidade.md) › [Elastic Stack](f309-m02-elastic-stack.md)

← [Uptime e Heartbeat](../m02-elastic-stack/f309-m02-a10-uptime-e-heartbeat.md) · [APM na prática](../m02-elastic-stack/f309-m02-a12-apm-na-pratica.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora que a gente já teve uma ideia aí de como é que funciona a METRICAS, como é que funciona o Uptime, a gente vai chegar numa parte aqui que mais inspira a cabeça do povo quando começa a trabalhar aí com a Elastic Stack. E eu estou falando de um camarada chamado de APM, Application Monitoring, Performance Monitoring. Esse APM, ele vai nos permitir trabalhar com rastreabilidade. E quando a gente tem rastreabilidade, tudo vai ficando mais fácil pra gente conseguir trabalhar ali nas nossas informações, nas nossas aplicações. Maravilha? Então, como que a gente vai fazer? Novamente, tem um arquivo de configuração do APM Server. A gente vai subir o APM Server e o mais bacana de tudo, eu tenho uma aplicaçãozinha aqui, que a gente vai deixar no ar, que é aquela app. E aquela aplicação, no final das contas, adivinha o que ela tem? Essa aplicação, ela está configurada a trabalhar com o APM. E aí a gente vai ter exatamente os resultados que a gente precisa, principalmente para conseguir demonstrar alguns pontos aqui pra você. Maravilha? Então, vamos nessa aí pra gente falar mais de APM. Seguinte, meu povo, APM, deixa eu chegar aqui no nosso Visual Studio Code. Eu vou criar uma facinha, já com um arquivinho aqui pra gente, de APM. Deixa eu colar aqui pra gente. Tá vendo aqui, ó, APM. E eu

**[01:40]** quero mostrar um pouquinho aqui pra você, como é que é esse arquivo, qual é que é desse arquivo. Basicamente, o APM Server roda na porta 8200, tá? Eu vou passar as principais configurações aqui pra você, em alguns pontos que eu queria falar, tá? Que é esse cara aqui, presta bem atenção. Run, tá? Que é Real User Monitoring, tá? Guarde bem esse cara, porque esse cara vai nos ajudar a gerar a rastreabilidade do front-end pro back-end. E isso, realmente, é de pirar a nossa cabeça, quando a gente for fazer isso. Maravilha? Então, vamos entender essa parada. Uma outra pegada aqui que tem, tá? Ele precisa do endereço do Elasticsearch, usuário e senha, aqui, para ele conseguir trabalhar. Ele fala qual que é o Index Pattern que ele vai trabalhar, que é o APM, tá? O Source Map que ele vai trabalhar, Kibana True, passando os endereços aqui do Kibana, aqui, pra gente.

**[02:42]** Bacana? Então, esse que é o nosso APM Server, tá? E agora, uma vez que a gente tem o APM Server, a gente vai configurar esse camarada no nosso Dockerfile, né? Então, vamos colocar aqui, Dockerfile não, no nosso Docker Compose. Então, vamos lá. Eu tenho aqui, APM, né? Esse é o endereço da imagem do APM, container name APM, e olha só, novamente, eu estou substituindo o arquivo APM Server Profilemon da minha máquina, tá? Pro APM Server, tá? Que está rolando aqui no computador. Bacana? No computador, não. Lá no container. E aqui, a porta para conseguir acessar, né? Networks e tudo mais. Legal? Então, vou salvar esse camarada e vou botar pra subir. Docker Compose, APE-B. E galera, não sei se você percebeu, mas vocês, com um arquivo desse pronto, com todas essas configurações, você consegue, no dia a dia, já desenvolver com todos esses processos de observabilidade, e quando você for trabalhar em produção, e provavelmente você não é a pessoa de infra, ou se você trabalha com Elastic, especificamente, vai ter um cluster pronto, com essas configurações ali, para que você consiga entender cada ponto que você está trabalhando ali no Kibana. Então, eu acho que uma coisa bem interessante que a gente pode trazer aqui, e tirar desse curso, é você conseguir entender esses conceitos de observabilidade, entender onde está cada coisa ali dentro do

**[04:23]** Kibana, e ainda conseguir trabalhar com isso, desse formato, de forma local. E em produção, obviamente, aí é um cluster com Elastic, etc, e aí é uma outra pegada. Show de bola? Então, APM. Vamos ver se esse cara está no ar. Logs APM. Aparentemente, está tudo em ordem. Já está mandando logs aqui pra gente. E agora, eu vou chegar aqui, e vou clicar em APM. E olha só que maneiro, galera. Olha só que maneiro aqui pra gente. A gente já está com um serviço aqui rodando. E agora, você vai perguntar, Wesley, que história é essa desse serviço rodando aí? Do que você está falando? Então, eu vou mostrar pra você, agora, no próximo vídeo, somente para esse vídeo não ficar extremamente grande. Porque a gente vai dar uma pincelada nessa aplicação, somente para você entender do que se trata, e como isso foi configurado para que essas coisas apareçam ali no Elastic. Então, vamos que vamos, até o nosso próximo vídeo.

---

← [Uptime e Heartbeat](../m02-elastic-stack/f309-m02-a10-uptime-e-heartbeat.md) · [APM na prática](../m02-elastic-stack/f309-m02-a12-apm-na-pratica.md) →
