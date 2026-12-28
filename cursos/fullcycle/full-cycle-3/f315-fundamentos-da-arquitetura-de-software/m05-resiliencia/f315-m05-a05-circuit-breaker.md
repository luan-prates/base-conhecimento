---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Fundamentos da arquitetura de software"
modulo: "Resiliência"
aula: 5
titulo: "Circuit breaker"
duracao: "05:59"
status: parcial
conteudo_id: 7491
video_id: "16d47de0-b4cb-4694-8659-0d7838e9e666"
temas: []
---

# Circuit breaker

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Fundamentos da arquitetura de software](../f315-fundamentos-da-arquitetura-de-software.md) › [Resiliência](f315-m05-resiliencia.md)

← [Rate limit](../m05-resiliencia/f315-m05-a04-rate-limit.md) · [API Gateway](../m05-resiliencia/f315-m05-a06-api-gateway.md) →

## Transcrição revisada pela plataforma

Vamos falar sobre um assunto chamado circuit breaker, que tem tudo a ver com o que falamos até agora. Vamos entender o que é o circuit breaker, como funciona e para que vamos utilizá-lo. 

 

O circuit breaker protege o sistema, fazendo com que as requisições feitas para ele sejam negadas, retornando um erro 500 no meio da história. Então, o que é o circuit breaker no final das contas? Imagine que você tem um circuito elétrico na sua casa e sua casa tem um disjuntor… para que serve esse disjuntor? Serve para, caso venha uma sobrecarga, um curto ou qualquer coisa desse tipo, ao invés de queimar tudo, esse disjuntor vai abrir o circuito, ou seja, vai fazer com que, ao invés da corrente elétrica continuar passando e estragar tudo na sua casa, ele abre o circuito e a coisa para por ali. Portanto, o circuit breaker funciona exatamente dessa forma nos sistemas. O circuito fica sempre fechado e um sistema falando com outro sistema. Porém, quando um sistema não estiver mais aguentando as requisições do outro e ele pode começar a encavalar, gerar todo aquele problema, o efeito dominó que falamos, o que a gente faz? Abrimos o circuito e toda vez que alguém tentar falar com esse sistema, já recebe o erro 500 até o sistema começar a se recuperar e fecharmos o circuito de volta. 

 

Temos alguns formatos de circuito no meio da história: a gente tem o circuito fechado, que é quando as nossas requisições chegam normalmente, ou seja, eu mando uma requisição e ela chega normal porque o circuito está fechado. Nós temos o circuito aberto, isto é, esse sistema está tomando tanta pancada que ele não aguenta mais, então abre o circuito, todo mundo que tenta acessar, recebe um 500 e a requisição volta. O importante de tudo isso é que a requisição vai voltar, não vai ficar esperando eternamente até um outro responder. Não deixará os outros sistemas lento, ele receberá o erro 500 e depois vai se virar para ver como faz, aí ele tem que ter suas próprias estratégias de resiliência. E temos um outro caso de circuit breaker, que é o meio aberto. Ele permite uma quantidade limitada das requisições para verificação, para ver se o sistema tem condição de voltar ao ar integralmente. 

 

Vamos lá, eu tenho o sistema e está aberto, todo mundo que tenta mandar requisição para mim, eu já nego. Então o que eu faço? Eu boto uma perninha aqui, os sistemas mandam algumas requisições e vejo se consigo responder. Não estou conseguindo? Circuito aberto. Depois de 2 segundos, abro a perninha e recebo umas requisições, não está dando? Circuito aberto. Depois de 4 segundos o que eu faço? Recebo umas requisições e vejo se dá ou não dá. Depois de 8 segundos eu espero, depois 16, depois 32, depois 64, depois um minuto, até que chegue uma hora em que ele percebe que eu estou conseguindo mandar as requisições, isto é, provavelmente eu estou me curando. Eu tenho self healing, até que chegue o momento em que eu volte ao normal. E isso é o famoso circuit breaker. 

 

Eu não sei se você já ouviu falar alguma vez, mas você pode implementar o circuit breaker no seu próprio sistema, com código, existem inclusive bibliotecas que fazem isso. Você pode fazer isso exatamente para conseguir segurar a sua aplicação e a aplicação dos outros, porém hoje em dia existem recursos mais modernos, quando estamos trabalhando, por exemplo, com service mesh, onde o circuit breaker é aplicado diretamente na rede. Portanto, o desenvolvedor não tem que ficar se preocupando com isso, você cria uma política interna na rede e, baseado nesta política, pode ir configurando e fazendo fine tuning. Essa é a ideia básica quando estamos falando de circuit breaker.

## Transcrição

> A legenda da plataforma termina em 05:19 de 05:59. O restante está pendente.

**[00:00]** Olá pessoal, tudo bem? Agora a gente vai falar sobre um assunto bem bacana, que é chamado de Circuit Breaker e ele tem tudo a ver com o que a gente falou até agora, tá? Então vamos entender o que é esse tal de Circuit Breaker, pra que que ele funciona e pra que que a gente vai utilizar esse camarada aqui. Vamos lá! O Circuit Breaker, ele protege o sistema fazendo com que as requisições feitas pra ele sejam negadas, ou seja, retornando um erro 500 aí no meio da história, tá? Então o que que é o Circuit Breaker no final das contas, pessoal? Basicamente, o que que acontece, você tem um, imagina que você tem um circuito elétrico lá na sua casa e a sua casa tem um disjuntor, tá?

**[00:46]** Pra que que serve aquele disjuntor no final das contas? Serve pra caso venha uma sobrecarga, um curto ou qualquer coisa desse tipo, ao invés de queimar tudo ali na sua casa, esse disjuntor ele vai abrir o circuito, ou seja, ele vai fazer com que ao invés da corrente elétrica continuar passando e danar tudo ali na sua casa, ele abre e a coisa parou por ali, legal? Então o Circuit Breaker, ele funciona exatamente dessa forma nos sistemas, o circuito ele fica sempre fechado, um sistema falando com outro sistema, tá? Porém, o que que acontece, quando um sistema não tiver mais aguentando as requisições do outro e ele pode começar a encavalar, a gerar todo aquele problema, o efeito dominó que a gente falou, o que que a gente faz?

**[01:44]** A gente abre o circuito e toda vez que alguém tentar falar com esse sistema, já recebe até esse sistema começar a se recuperar e a gente fechar o circuito de volta, legal? Então a gente tem alguns formatos de circuito aí no meio da história, a gente tem o circuito fechado, que é quando as requisições nossas, elas chegam normalmente, ou seja, eu mando uma requisição e ela chega normal, porque o circuito está fechado, aquela parada ali que eu falei pra você. Aí a gente tem o circuito aberto, ou seja, esse sistema está tomando tanta sabugada aqui galera, está tomando tanto que ele não aguenta, então abre o circuito, todo mundo que tenta acessar ele, recebe um 500 e daí a requisição já volta, o importante de tudo isso galera, é que a requisição ela vai voltar, ou seja, esse cara não vai ficar esperando eternamente até um outro cara responder, não vai deixar os outros sistemas lentos, ele vai receber erro 500 e depois que ele receber o erro 500, aí ele vai se virar pra ver como ele faz, aí ele tem que ter as suas próprias estratégias de resiliência, ok?

**[03:00]** E a gente tem um outro caso aqui de Circuit Breaker, que é o meio aberto, tá? O que é o meio aberto? O meio aberto ele permite uma quantidade limitada das requisições pra verificação se o sistema tem condição de voltar ao ar integralmente, então vamos lá, vamos lá o seguinte, eu tenho o sistema, tá aberto, todo mundo que tenta mandar requisição pra mim eu já nego, aí o que eu faço? Eu boto uma perninha aqui ó, e os sistemas mandam alguma requisição, e eu vejo se eu consigo responder, não tô conseguindo, opa, circuito aberto. Depois de dois segundos, eu abro a perninha, recebo umas requisições, opa, não tá dando, circuito aberto.

**[03:46]** Depois de quatro segundos, o que que eu faço? Recebo umas requisições e vejo se dá, não dá, ponto. Ah, depois de oito segundos, eu espero, depois de dezesseis, depois trinta e dois, depois sessenta e quatro, depois um minuto, até que chega uma hora, ele percebe que eu tô conseguindo mandar as requisições, e ou seja, provavelmente eu tô me curando, ou seja, eu tenho aquela parada de self-healing, até que chega um momento que eu voltei ao normal. Então é isso que é o famoso circuit breaker, eu não sei se você já tinha ouvido falar alguma vez, mas você pode implementar o circuit breaker no seu próprio sistema, com código, inclusive bibliotecas, que fazem isso, tá?

**[04:34]** Você consegue fazer isso exatamente para conseguir segurar a sua aplicação e a aplicação dos outros. Porém, contudo, entretanto, todavia, hoje em dia existem recursos mais modernos, quando a gente está trabalhando, por exemplo, com service mesh, onde o circuit breaker é aplicado diretamente na rede, então o desenvolvedor não tem que ficar se preocupando com isso, você cria uma política interna na rede, e aí baseado nessa política você pode ir configurando e fazendo o fine-tuning disso aí, legal? Então essa que é a ideia básica aí, quando a gente está falando de circuit breaker, maravilha? Então é isso aí, meu povo!

---

← [Rate limit](../m05-resiliencia/f315-m05-a04-rate-limit.md) · [API Gateway](../m05-resiliencia/f315-m05-a06-api-gateway.md) →
