---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Observabilidade"
modulo: "Prometheus"
aula: 18
titulo: "Trabalhando com Counter"
duracao: "08:01"
status: transcrita
conteudo_id: 7172
video_id: "c051e2c7-4fa7-41ae-9b8a-64c368954699"
temas: []
---

# Trabalhando com Counter

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Observabilidade](../f309-observabilidade.md) › [Prometheus](f309-m03-prometheus.md)

← [Criando métrica do tipo Gauge](../m03-prometheus/f309-m03-a17-criando-metrica-do-tipo-gauge.md) · [Criando histogram](../m03-prometheus/f309-m03-a19-criando-histogram.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Uma das métricas que, com certeza, a gente tem que usar bastante, provavelmente, é a métrica do contador, ou seja, métricas que as coisas só vão incrementando, como número de vendas, número de visitas, ou qualquer coisa desse tipo. Nesse exemplo que a gente vai trabalhar, a gente vai trabalhar com o contador para que a gente consiga trabalhar. Então, aquela nossa métrica famosa e chamada de counter. Vamos dar uma brincadeira aqui. A gente tem a quantidade agora de online users que a gente vai passar aqui para a nossa aplicação, mas eu vou adicionar mais um cara agora aqui. O outro cara que eu vou colocar vai ser HTTP requests total. O que isso aqui vai trazer aqui para mim, no final das contas, o total de requisições que já foram feitas. Você concorda comigo que não tem como diminuir as requisições, só tem como incrementar. Então, nesse caso, a gente consegue trabalhar.

**[01:01]** Então, eu vou colocar aqui, prometheus.newcountervect. E esse cara aqui, a gente vai ter que passar as opções aqui também. counteropt aqui pra gente, e agora a gente vai dar uma brincada com esse cara aqui também. Outra coisa que a gente vai ter que passar aqui é, se não me engano, é um slice de string, onde eu posso passar algum valor específico em relação a labels e coisas desse tipo. Mas, vamos lá. Então, eu vou fazer o seguinte. Primeira coisa, eu vou passar o name, e o name eu vou chamar de GoApp HTTP Requests Total. E Wesley, cadê suas aspas?

**[01:59]** Aqui. Show de bola! E o outro cara que eu vou passar, que a gente já está acostumado, é o nosso querido help. Count of all HTTP requests for Go. E é count. Então, esse cara aqui é o cara que a gente vai conseguir trabalhar. Legal? Deixa eu ver se eu preciso obrigatoriamente passar esse cara aqui. Depois a gente pode botar o código de erro, ou qualquer coisa desse tipo. Então, agora aqui eu tenho um HTTP Requests Total. Legal? E agora que a gente tem esse cara aqui, é bem interessante porque a gente consegue fazer algumas coisas desse tipo. Deixa eu colocar até... Vamos deixar assim, por enquanto. Depois a gente dá uma mudada. Agora, o que eu vou fazer? Eu preciso registrar. R.mustRegister, e eu preciso registrar o HTTP Requests Total.

**[03:04]** Legal? Então, está registrado esse cara agora aqui. Agora, como que a gente consegue brincar com esse cara? Eu vou fazer o seguinte, deixa eu até... Deixar isso aqui assim. Eu vou criar um outro endpoint. Eu vou chamar http.handle, e eu vou... Tanto handle, é só o barra que eu vou colocar. Então, quando a gente acessar a ROM da parada, o que vai acontecer? Eu vou utilizar o promhttp. E nesse promhttp, eu vou dar um instrumental handler counter. E agora, eu tenho que passar o HTTP Requests Total aqui pra gente, e depois desse cara, a gente tem que passar o quê? No final das contas... Opa! É isso.

**[04:03]** A gente tem que passar uma função ali dos nossos requests que a gente vai querer. Então, eu vou criar um request aqui, um handler, uma função, para que a gente consiga lidar tanto com a request, quanto com o response. Legal? Então, eu vou chamar isso aqui de... Vamos ver, vamos ver... Um nome bem bacana. ROM. Então, eu vou chamar isso aqui de ROM. Dois pontos, igual. E aí, eu vou colocar HTTP handler func, aqui pra mim. E agora, aqui, eu tenho que passar uma função que vai receber o nosso HTTP.requestToWriter, que é o nosso response, no final das contas, e o HTTP.oNossoRequest. É o responseToWriter e o nosso request. Legal? E agora, aqui, o que vai acontecer com esse cara?

**[05:03]** A gente simplesmente vai fazer o seguinte. O WriteHeader, eu vou falar que o código HTTP é o status. Ok? Então, o erro 200, não. Só o 200. Status. Ok? E eu também vou colocar W.Write, aqui nesse cara, pra gente colocar uma mensagenzinha pra aparecer lá também, né? Então, essa mensagem que eu vou colocar vai ser a seguinte, ó. Hello, full cycle. Aqui pra gente. Tudo bonitão, tudo certinho. Agora, por que que ele tá dando esse robuzarro? HTTP.random func? É isso mesmo, não é random, é handler func.

**[05:54]** handler func. Aí! Agora sim. Agora que eu já tenho esse handler func, esse cara aqui, eu vou passar esse home aqui pra gente. Show de bola! Então, o que eu tô querendo dizer aqui vai ser o seguinte, tá? Toda vez que o cara acessar a barra, ele vai, provavelmente, aumentar esse contador e executar essa função aqui, que no final das contas, retorna pra gente o que a gente vai imprimir na tela e a gente pode pegar os dados do request ou qualquer coisa desse tipo. Se eu não esqueci nada, a gente pode fazer um teste agora aqui. Vamos lá. Barra metrics. GoAppOnlineUsers. E por que que esse camarada nosso não tá aparecendo?

**[06:48]** Provavelmente, eu esqueci de alguma coisa. Ah! Deixa eu acessar uma vez a nossa aplicação, né? Hello, full cycle. Agora vamos acessar as nossas métricas. Agora sim, ó. HttpRequestIsTotal é count of all HTTP requests for GoApp. E agora o total aqui pra gente, ó. Totalizou 1. Tá vendo? Vamos acessar de novo. De novo, de novo, de novo, de novo. Vamos acessar o metrics e agora o total tá 6. Então, olha só que bacana, galera. Cada vez que o Prometheus for acessar a nossa página, ele tá mudando aquele gauge que a gente estava trabalhando, mas ao mesmo tempo, conforme as pessoas vão acessando a nossa página, como um exemplo aqui, aquele contador vai acontecendo automaticamente para a gente e a gente consegue pegar o total de requests. Legal? Então, olha só. A gente já tem mais uma métrica que a gente consegue trabalhar ali com o Prometheus. Show de bola?

**[07:54]** Então, temos gauge, temos counter ali pra trabalhar. Até o nosso próximo vídeo.

---

← [Criando métrica do tipo Gauge](../m03-prometheus/f309-m03-a17-criando-metrica-do-tipo-gauge.md) · [Criando histogram](../m03-prometheus/f309-m03-a19-criando-histogram.md) →
