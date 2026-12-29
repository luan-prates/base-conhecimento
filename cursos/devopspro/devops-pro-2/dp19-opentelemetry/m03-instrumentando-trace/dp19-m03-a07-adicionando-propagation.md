---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "OpenTelemetry"
modulo: "Instrumentando Trace"
aula: 7
titulo: "Adicionando Propagation"
duracao: "13:15"
status: transcrita
conteudo_id: 1243
video_id: "c0541659-5bd4-4c36-9381-6f8e4c349faa"
temas: []
---

# Adicionando Propagation

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [OpenTelemetry](../dp19-opentelemetry.md) › [Instrumentando Trace](dp19-m03-instrumentando-trace.md)

← [Adicionando o o Jaeger](../m03-instrumentando-trace/dp19-m03-a06-adicionando-o-o-jaeger.md) · [Enriquecendo seus Traces e Spans](../m03-instrumentando-trace/dp19-m03-a08-enriquecendo-seus-traces-e-spans.md) →

## Conteúdo

Lista Espera do curso de automação com Python, N8N e IA

[https://dvpro.co/lista-auto-dop](https://dvpro.co/lista-auto-dop)

Código do Projeto:

[https://drive.google.com/file/d/15_ZQWFukxU55dH1ZB8RNszJu2yjFCGaj/view?usp=sharing](https://drive.google.com/file/d/15_ZQWFukxU55dH1ZB8RNszJu2yjFCGaj/view?usp=sharing)

## Transcrição

**[00:00]** Bom, então agora nós vamos implementar o Propagation para pegar o Correlation ID do meu primeiro serviço, o app A, e enviar para o app B. Então, para isso, vamos voltar lá no nosso código e fazer essa implementação. Para implementar o Propagation, eu vou ter que adicionar aqui no meu import a propagação. Utilizar aqui, criar um propagator que vai propagar essas informações. Então, eu vou vir aqui em trace, certo? aqui e vou botar aqui no meu from um open telemetry.trace.propagation.tracecontext.

**[00:57]** E aí eu vou adicionar aqui o trace context test map propagator, certo? trace context test map propagator, certo? Vai ser o meu propagador, que vai pegar e vai adicionar o correlation ID pra enviar no meu request e também vai pegar do request e vai utilizar, certo? Então, eu vou pegar ele aqui, eu vou agora vir aqui e vou criar esse propagator. Vou colocar ele aqui em cima. Não, pode botar aqui embaixo mesmo. E aí eu vou inicializar aqui o meu propagator. Que vai ser esse trace context test map propagator. Certo? E aí agora, o que eu vou fazer?

**[01:44]** Eu vou vir aqui peraí vou vir aqui no meu app.py e aí eu vou fazer o seguinte eu preciso ter duas rotinas aqui eu preciso ter a rotina em que eu vou verificar se eu tenho um correlation ID na requisição e eu preciso também enviar esse correlation ID esse ID caso ele já exista o caso eu tenha criado então primeira coisa que eu vou fazer é vir aqui no meu código e eu vou verificar se eu tenho esse correlation ID se eu tenho esse correlation id, se eu tenho aqui um id criado. E aí, para isso, o que eu vou fazer? No início aqui do meu request, antes de criar aqui esse meu primeiro spam, eu vou vir aqui e vou verificar se eu tenho esse contexto, certo?

**[02:40]** Que vai ser o meu correlation id. E aí, eu vou dar uma olhada aqui, ó. Eu vou pegar o meu propagator e aí eu vou tentar fazer uma extração. E aí, para fazer essa extração, eu vou pegar o header da requisição. Propagator.extract. Aqui, ó. Request, eu vou pegar aqui do meu request, aqui, eu vou verificar com o propagator, que eu criei aqui antes, se eu tenho aqui esse contexto. Inclusive, eu vou importar esse cara, botar aqui o propagator, e aí, com esse contexto, eu vou colocar ele aqui dentro. Fabrício, mas e se não tiver esse contexto lá criado?

**[03:27]** Não tem problema. Ele vai vir nulo aqui. Eu vou colocar nulo e está tudo certo. Não tem problema nenhum. Legal. Então, adicionei aqui o contexto. E agora, eu tenho que, além de verificar se existe e adicionar aqui no meu spam, eu preciso também enviar esse ID, esse correlation ID, esse contexto, caso eu já tenha. E aqui no caso, eu vou ter. Porque se ele não existe aqui, ele vai existir a partir do momento que eu crio esse spam. Então, agora, o que eu vou fazer? Toda vez que eu for fazer uma requisição HTTP, que eu for chamar em um microserviço, eu tenho que enviar esse cara também. Eu tenho que pegar esse ID, esse meu contexto, e eu preciso enviar isso na minha propagação.

**[04:21]** Tenho que enviar isso no meu contexto. E aí, como é que eu vou fazer isso? Adicionando isso no header da minha requisição e aí, pra fazer isso eu vou vir aqui antes da chamada da minha requisição, eu vou vir aqui, né, e vou criar um header, que no caso aqui eu ainda não tinha criado, vou botar aqui um header, vou botar ele aqui vazio, ok? E aí eu vou utilizar o propagator inject, que aí se eu tiver já o contexto, o propagador vai ter esse contexto lá, e aí eu adiciono aqui com o inject. E aí, aqui, na minha requisição, eu vou adicionar o header. E aí, no B, quando eu chamar o B, o B vai ter ali o correlation ID no header, e aí eu vou fazer aqui a extração.

**[05:16]** Tão simples quanto isso. Duas linhas de código, aqui, resolvem. Então, de novo, esse conceito ele tem em todas as linguagens. É só você ver como vai implementar, ok? Então agora, eu vou vir aqui e vou executar aqui de novo o build. E aí vamos ver aqui o resultado. Eu vou fazer até o seguinte aqui, eu vou dar um docker com o pose down pra gente matar ali o Jager também pra ele limpar lá a base do Jager a gente não tem ali os dados anteriores legal vamos ver aqui agora deixa eu atualizar aqui beleza aqui o meu search Agora eu vou verificar a aplicação.

**[06:05]** A aplicação está tudo certo. E aí agora deixa eu atualizar aqui. Beleza. E fazer aqui a chamada. Vamos lá. Send request aqui. A e B. E aí agora eu vou dar um refresh. Vamos ver aqui o A. Agora eu vou fazer um find. Olha lá como é que mudou. Olha agora sim. Porque agora eu tenho o meu trace e eu tenho o app A e o app B. Se eu vir aqui, olha lá. Eu tenho o spam principal da aplicação A. Eu tenho aqui o app A, também aqui que é o segundo spam. E eu tenho aqui o app B, que é o spam da minha aplicação B. Como ele não chama nenhum outro serviço, beleza, ele só tem o primeiro spam, que foi o que a gente viu antes, que a gente viu no vídeo anterior.

**[06:58]** Ele não tem aqui a chamada, beleza, está certo. Agora eu vou fazer o seguinte. Eu vou vir aqui no Compose e vou alterar esse comportamento. Agora ele vai ter chamada. Eu vou vir aqui e eu vou fazer uma brincadeira aqui maneiro. Eu vou pegar aqui o B, vou chamar aqui o C. E eu vou fazer o seguinte. Aqui no A, eu vou chamar o C também. Eu vou chamar o B e eu vou chamar o C. Olha lá, eu vou fazer o seguinte. Aqui, ó, no A, eu vou chamar o C também. Eu vou chamar o B e eu vou chamar o C. Olha lá, eu vou chamar os dois, tá? E aí vamos ver o que vai acontecer. Vamos ver aqui, ó. O que eu estou fazendo? Deixa eu ilustrar aqui, porque fica melhor da gente entender. O que eu fiz aqui? Deixa eu pegar aqui. Ó, eu peguei aqui, né?

**[07:45]** Ah eu pegar aqui. Eu peguei aqui. Ah, tem aqui embaixo. Eu peguei aqui. Eu fiz esse cenário aqui. O app A chama o app B. E o B chama o app C. Só que o app A, ele também chama o app C. Assim. Tá? Ficou assim. O A chama 2 e o B chama o C. E o C vai ser chamado duas vezes, né? Então beleza, vamos lá deixa eu construir aqui de novo, e aí vamos ver isso aqui e aí, vamos lá deixa eu abrir aqui de novo, beleza IEG deixa eu chamar aqui, fazer a requisição. E olha lá, o app A chamou o app B, chamou o app C e chamou o app C também.

**[08:31]** Eu mostro aqui todos os serviços sendo chamados. Agora, vamos dar uma olhada aqui no IEG. Vou pegar aqui, Find 3. Olha só que maneiro. Olha só que legal. Olha aqui. Olha só que maneiro olha só que legal olha aqui, olha só que top, mano eu tenho aqui o app A aí o app A, ele chama o app B e o B, ele chama o C e aí eu tenho aqui o filho o C, ele só vai ter o primeiro e aqui, em paralelo não é em paralelo porque eu não botei threads separadas mas no mesmo nível aqui do child, do spam filho, eu tenho um outro filho que é criado para chamar o C. Então aqui, eu tenho aqui o principal, o spam principal.

**[09:18]** Ele cria aqui um spam filho para chamar o app B. E aí o app B chama o C. E aqui, ao mesmo tempo, logo depois eu tenho a criação de um outro filho, de um outro spam filho que chama o C. E aqui, eu consigo ver claramente que eu estou fazendo essa chamada aqui. Estou fazendo a chamada dessa forma. E ele mostra aqui a duração de cada chamada. Eu consigo ver onde é que tá o gargalo tá vendo eu consigo aqui ó aqui ó pequenininho aqui a chamada do ser aqui ó tá vendo eu consigo ver exatamente o meu fluxo e o legal do Jäger é que eu aqui não é uma aula de Jäger mas assim o legal do Jäger é que eu consigo visualizar dessa forma aqui, os spans e aqui, ó, se eu vir em System Architecture, olha aqui, olha só que legal, eu consigo ver exatamente a mesma coisa que eu desenhei lá no diagrama aqui, ó, a mesma coisa que tá aqui, tá aqui, e aí eu consigo ver que realmente tá da forma que eu desenhei aqui, ó, posso botar essa forma ele mostra que a quantidade de requisições que foram feitas é muito muito maneiro cara é muito muito maneiro e aí eu posso fazer aqui também o seguinte ó eu vou vir aqui no meu com pose e eu vou adicionar aqui ó uma latência vou botar ele aqui para simular um atraso. Está vendo? Eu vou botar aqui para ele simular um atraso.

**[10:48]** Aqui já até estava. Está vendo? Um atrasozinho. E aí eu vou botar aqui para ele simular aqui também no C. E aí a gente consegue ver aqui no caso o que acontece. Deixa eu mostrar aqui no código o que ele vai fazer. Quando eu faço isso aqui no meu código, o que eu faço aqui? Deixa eu pegar aqui. Deixa eu pegar ele aqui no meu código. Eu vejo aqui, se eu tiver a latência definida, for maior que zero, eu vou pegar aquele valor que eu coloquei aqui, 100, e eu vou sort aquele valor que eu coloquei aqui, 100, e eu vou sortear um valor aqui de zero até esse valor, e aí eu vou fazer um delay, eu vou fazer um sleep aqui em alguns segundos, tá?

**[11:38]** E aí, se eu vir aqui agora, beleza, executou. Se eu vir aqui agora e fazer a requisição, ele vai demorar um pouquinho, beleza? Aqui até que foi rápido, né, mas também que são mil segundos. E aí, se eu olhar aqui agora, né, eu consigo ver, se eu executar aqui, ó, eu consigo ver, ó, a variação entre as requisições, ó. Esse aqui levou 36 mil segundos, esse aqui levou 327, e aí eu consigo abrir aqui, expandir Esse aqui levou 36 milissegundos. Esse aqui levou 327. E aí eu consigo abrir aqui, expandir, ó. E eu consigo ver onde é que tá o gargalo. Tá vendo? Aqui, ó. Olha como é que a chamada no C aqui, ó. Já foi muito maior. E eu consigo, inclusive, comparar. Posso marcar esse aqui. Posso marcar esse aqui e fazer a comparação.

**[12:24]** Olha lá. Ele mostra aqui a comparação entre os dois. O set expanse, a duração, tudo mais. Ele mostra aqui o fluxo. Então, cara, aqui eu consigo trabalhar com as informações aqui do meu fluxo, dos meus micro serviços. Você vê que eu tenho uma visão ampla do que aconteceu no fluxo como um todo. Certo? Cara, maneiríssimo, né? Maneiríssimo isso aqui. Agora que você entendeu como criar essa estrutura base com o trace, com o span, colocando correlation ID,, utilizando a propagação vamos agora enriquecer esses dados, colocando aqui os atributos, colocando aqui os eventos e tudo mais

---

← [Adicionando o o Jaeger](../m03-instrumentando-trace/dp19-m03-a06-adicionando-o-o-jaeger.md) · [Enriquecendo seus Traces e Spans](../m03-instrumentando-trace/dp19-m03-a08-enriquecendo-seus-traces-e-spans.md) →
