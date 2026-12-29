---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "OpenTelemetry"
modulo: "Instrumentando Trace"
aula: 3
titulo: "Conceitos básicos de Tracing"
duracao: "07:47"
status: transcrita
conteudo_id: 1239
video_id: "342468f2-cbba-44b6-8ce6-f8c62061c6ca"
temas: []
---

# Conceitos básicos de Tracing

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [OpenTelemetry](../dp19-opentelemetry.md) › [Instrumentando Trace](dp19-m03-instrumentando-trace.md)

← [O que é Tracing](../m03-instrumentando-trace/dp19-m03-a02-o-que-e-tracing.md) · [Configuração do OpenTelemetry](../m03-instrumentando-trace/dp19-m03-a04-configuracao-do-opentelemetry.md) →

## Conteúdo

Lista Espera do curso de automação com Python, N8N e IA

[https://dvpro.co/lista-auto-dop](https://dvpro.co/lista-auto-dop)

Código do Projeto:

[https://drive.google.com/file/d/15_ZQWFukxU55dH1ZB8RNszJu2yjFCGaj/view?usp=sharing](https://drive.google.com/file/d/15_ZQWFukxU55dH1ZB8RNszJu2yjFCGaj/view?usp=sharing)

## Transcrição

**[00:00]** Bom, então agora que você entendeu o que é log, o que é o trace, e onde é que eu vou utilizar o trace, vamos entender aqui os componentes que fazem parte do trace. Como é que eu faço para criar o meu trace? E o primeiro conceito aqui que você vai utilizar é justamente o conceito do trace. Toda vez que você vai fazer a instrumentação da sua aplicação para trabalhar com o trace, você precisa criar o trace. O que é esse trace? Ele é o caminho completo da requisição. Então, o trace, cada trace, ele vai representar uma chamada aqui, que foi feita e voltou.

**[00:45]** Todo o fluxo de uma requisição sendo executado com sucesso ou não. Eu posso ter um trace que no final aqui ele retornou com erro. Teve algum erro ali no processamento e ele retornou com erro. Ou, o que a gente espera, é que ele execute com sucesso. Mas cada trace, cada registro de uma requisição que eu faço, vai ser um trace. E aí dentro do trace eu vou ter o quê? Eu vou ter os eventos que vão acontecer aqui dentro dele. E aí esse cara eu vou chamar de spam. Então cada evento que acontece dentro do traceace ele vai ser chamado de spam e aí esse evento ele vai acontecer dentro de um micro serviço então eu posso ter vários spam relacionados ao micro serviço certo vou até colocar aqui meio que colorida a parada. Por exemplo, esses spans aqui, esses eventos, esses acontecimentos, eles aconteceram ali dentro de uma instância, dentro de um microserviço.

**[01:54]** E eu posso ter aqui o evento, o acontecimento, rolando também em outro microserviço. E aqui, mesma coisa, em outro micros micro serviço e aqui ó mesma coisa em outro micro serviço e por aí vai a gente vai ver um desenho parecido como esse aqui no IEG quando a gente instrumentar tudo na hora da gente consultar as informações vai ficar muito claro aqui a visualização na do Trace utilização do trace e também do spam. Agora, dentro do spam, eu vou ter também alguns outros elementos. Eu vou ter aqui dentro do spam os atributos, ou os atributos. E são eventos chave valor que me ajudam a armazenar informações relacionadas aqui ao meu spam.

**[02:42]** Então, por exemplo, digamos que esse spam aqui ele representa sei lá uma chamada http ele vai mostrar aí para mim qual foi o endpoint que eu tô chamando na qual é o pé que eu tô chamando se for uma query do banco se eu tiver esses para representar uma query de banco ele pode mostrar ali a query que eu estou fazendo ou se é uma query que é de leitura ou que é uma query que eu estou alterando ali o valor do banco ou fazendo uma criação e por aí vai. Então os atributos são elementos chave valor que eu adiciono aqui no spam para enriquecer as informações desse meu spam. Eu posso colocar o nome de um serviço, posso colocar aqui o dado que eu quiser, que fizer sentido ali para eu entender melhor a informação ali da chamada, entender melhor o fluxo.

**[03:39]** Um outro conceito muito importante aqui são os eventos. E aí, putz, você falou aqui, Fabrício, que o spam é um evento? Sim, ele é um evento, mas eu posso colocar dentro do spam também a representação de um evento, botar a mensagem do evento que está sendo referenciado aqui ao spam. Isso é utilizado para deixar de uma forma mais amigável ali o que eu estou fazendo dentro desse spam. Qual é o evento que eu estou chamando ali que disparou esse spam, ou que eu registrei esse spam. O outro ponto também que eu posso colocar aqui, junto no meu spam, além do evento também, é também aqui o status.

**[04:26]** Eu posso dizer qual é o status desse spam, se esse status é um retorno com sucesso, se é um erro, se a chamada foi feita com sucesso ou se não foi. Então, aqui eu posso registrar também o status. E um ponto muito importante é o seguinte, você pode estar pensando aí, pô, Fabrício, legal, você falou aqui sobre o trace, falou sobre o spam, sobre atributo, evento, status, mas, cara, como é que eu faço, como é que eu faço para pegar ali os meus spans, pegar diversos eventos e linkar em um único trace? Porque, pô, eu estou trabalhando com diversas aplicações, eu estou trabalhando com dados, com chamadas que estão trafegando entre microserviços. Como é que eu faço para relacionar todos esses eventos que estão em microserviços diferentes e consigo montar essa minha informação.

**[05:29]** É aí que mora um conceito importantíssimo no Trace, que faz isso ser possível, que é o Correlation ID. Esse cara aqui, Correlation ID. A gente vai ver isso muito claro também quando a gente estiver instrumentando e verificando as informações. Mas esse Correlation ID, ele vai ser o ID que representa esse trace, a chamada completa, o fluxo completo, e ele vai ser adicionado em cada um desses spans. Então, toda vez que eu mudar de um microserviço para o outro, fazer uma chamada HTTP, fazer uma chamada REST, eu vou enviar esse Correlation ID, eu vou enviar esse ID aqui do trace para que eu consiga registrar aqui os spans nesse mesmo trace, certo?

**[06:25]** E aí, o processo que eu faço aqui, a informação que eu passo e eu trato isso nos meus serviços, eu chamo aqui de context propagation. Então, o context propagation é a forma que eu faço para enviar esse contexto, enviar esse correlation ID aqui nas chamadas da minha aplicação, do meu fluxo, e eu registro isso no meu spam. Então, sem o context propagation, eu não consigo linkar essas chamadas em um trace único. E aí, implementar trace fica, cara, praticamente impossível. Então, eu vou mostrar para você como fazer isso aqui na hora que a gente for implementar aqui a instrumentação, certo?

**[07:15]** Então, não se preocupa se ficou um pouco abstrato esses conceitos, mas você vai ver isso na prática. Mas é importante você saber o que é trace, o que é um span, o que é um atributo saber o que é Tracing, o que é um Spam, o que é um Atributo, o que é um Evento, o que é um Status, o que é o Correlation ID e o que é o Context Propagation. Porque tudo isso forma o Trace, certo? Então, agora que você entendeu aqui esses conceitos, sabe a função de cada um deles, vamos partir agora para a instrumentação.

---

← [O que é Tracing](../m03-instrumentando-trace/dp19-m03-a02-o-que-e-tracing.md) · [Configuração do OpenTelemetry](../m03-instrumentando-trace/dp19-m03-a04-configuracao-do-opentelemetry.md) →
