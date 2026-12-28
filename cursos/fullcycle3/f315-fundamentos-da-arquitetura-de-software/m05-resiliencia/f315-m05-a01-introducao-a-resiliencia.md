---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Fundamentos da arquitetura de software"
modulo: "Resiliência"
aula: 1
titulo: "Introdução a resiliência"
duracao: "04:18"
status: transcrita
conteudo_id: 7487
video_id: "d3ced104-2ff7-4d34-95e2-79ddb745bbd7"
temas: []
---

# Introdução a resiliência

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Fundamentos da arquitetura de software](../f315-fundamentos-da-arquitetura-de-software.md) › [Resiliência](f315-m05-resiliencia.md)

← [Proxy reverso](../m04-escalabilidade/f315-m04-a04-proxy-reverso.md) · [Proteger e ser protegido](../m05-resiliencia/f315-m05-a02-proteger-e-ser-protegido.md) →

## Transcrição revisada pela plataforma

Agora começamos uma parte extremamente poderosa, que nos ajuda com esses pilares que temos em relação a software. Estávamos falando sobre performance e escalabilidade e agora vamos falar sobre resiliência. Não tem como falarmos sobre resiliência sem entender o que ela é. Eu acredito que muitas vezes você possa ter participado de palestras e ter escutado pessoas falando que precisam de resiliência no sistema, mas o que é essa bendita resiliência? Como ela consegue me ajudar? Então, primeiramente, temos que entender o seguinte: a resiliência é um conjunto de estratégias adotadas intencionalmente para a adaptação de um sistema quando uma falha ocorre. Tem uma imagem muito famosa na internet que fala sobre resiliência, dizendo o seguinte: resiliência, você dobra ou quebra. Portanto, quando estamos trabalhando em um software e acontece alguma situação de erro, ele simplesmente pode explodir uma exception e dane-se aquela requisição ou ele pode perceber que tem algo errado e ter uma estratégia, um plano B, para mesmo assim, atender a requisição de um cliente, nem que seja parcialmente. Logo, resiliência basicamente é o poder que temos de nos adaptar quando algo que não estamos esperando aconteça. 

 

Agora, o grande ponto é que quando estamos falando em resiliência, isso tem que ser feito de forma intencional, porque se você não fizer de forma intencional, você não saberá qual vai ser o comportamento da sua aplicação quando algo der errado. Hoje em dia não dá mais para fazer software e jogar a culpa no fulano ou ciclano. Por exemplo, eu precisava acessar o sistema de CEP, mas estava fora do ar, então, vou falar que o cara não consegue criar um usuário porque eu não tenho os dados do CEP. Quais são as outras formas que eu consigo fazer caso o CEP não funcione? O sistema da gateway de pagamento estava fora para processar a aplicação, vou perder a venda? Como consigo trabalhar de uma forma que eu possa processar isso depois, caso o sistema esteja fora? Isso é resiliência... Precisamos adaptar o nosso software para que ele consiga ter um plano B, plano C e plano D. 

 

Uma coisa que podemos ter absoluta certeza é que o nosso software vai falhar, por nossa culpa que programamos errado ou por culpa de softwares em volta dele, que vão fazer com que o nosso software de erro. O grande ponto é o quão resiliente você vai estar para entregar a melhor experiência possível para o cliente. Ter estratégias de resiliência, nos possibilita minimizar os riscos de perda de dados e transações importantes para o negócio. Como eu disse, imagina que uma gateway de pagamento está fora, eu vou fazer o pagamento e não é possível, eu vou perder a venda? O que posso fazer nessa situação? Isso é pensar em resiliência, é pensar que coisas erradas dão errado. O software falha, o software tem bug e o software tem problema de rede. Muitas coisas podem dar errado que estão fora do seu controle. Resiliência, você dobra ou você quebra! Agora, o grande ponto daqui para frente, são as estratégias que podemos trabalhar em relação à resiliência. E isso vamos ver no nosso próximo vídeo.

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente começa uma parte extremamente poderosa, que nos ajudam aí com esses pilares que a gente tem em relação à software. A gente estava falando sobre performance, escalabilidade e agora a gente vai falar sobre resiliência. E não tem como a gente falar sobre resiliência sem entender o que é a bendita da resiliência. Eu acredito que muitas vezes você já possa ter participado de palestras, ter gente falando muito preciso de resiliência no meu sistema, mas o que é essa bendita da resiliência? Como que ela consegue me ajudar aqui? Então primeiramente a gente tem que entender o seguinte, resiliência é um conjunto de estratégias adotadas intencionalmente para a adaptação de um sistema quando uma falha ocorre. Tem uma imagem muito famosa na internet que fala sobre resiliência e fala o seguinte, resiliência, você se dobra ou quebra. Então o que acontece é o seguinte, quando a gente está trabalhando em um software, esse software se acontece alguma situação de erro, ele simplesmente pode explodir uma exception e dane-se aquela requisição, ou ele pode perceber que tem algo errado e ter uma estratégia, um plano B para ainda assim atender a requisição de um cliente, nem que seja parcialmente.

**[01:35]** Então resiliência basicamente é o poder que a gente tem de se adaptar a quando algo que a gente não está esperando aconteça. Agora o grande ponto é que quando a gente está falando em resiliência, isso tem que ser feito de forma intencional, porque se você não fizer isso de forma intencional, você não sabe qual vai ser o comportamento da sua aplicação quando algo der errado. E hoje em dia não dá mais para fazer software jogar a culpa no fulano, no ciclano. Ah, eu precisava acessar o sistema de CEP, mas estava fora do ar, eu vou falar agora que o cara não consegue criar um usuário porque eu não tenho os dados do CEP. Poxa, quais são as outras formas que eu consigo fazer caso o CEP não funcione? Poxa, o sistema da gateway de pagamento estava fora para processar a aplicação do cara, eu vou perder a venda? Como que eu consigo trabalhar de uma forma que eu consiga processar isso depois caso o sistema esteja fora? Isso é resiliência, galera. A gente precisa adaptar o nosso software para que ele consiga ter plano B, plano C, plano D. Uma coisa que a gente pode ter absoluta certeza é que o nosso software vai falhar, ou por nossa culpa que programamos errado, ou por culpa de softwares em volta dele que vão fazer com que o nosso software dê erro. O grande ponto é o quão resiliente você vai estar para entregar a melhor experiência possível para o cliente. Legal? Ter estratégias

**[03:17]** de resiliência nos possibilita minimizar os riscos de perda de dados e transações importantes para o negócio. Como eu disse para você, imagina uma gateway de pagamento está fora, eu vou fazer o pagamento, está fora, eu vou perder a venda? O que eu posso fazer nessa situação? Isso galera, é pensar em resiliência, é pensar que coisas erradas dão errado. O software falha, o software tem bug, o software tem problema de rede, muitas coisas podem dar errado que estão fora do seu controle. Ou você dobra, ou você quebra.

**[04:05]** Tá bom? Agora o grande ponto daqui para frente é quais são as estratégias que a gente pode trabalhar em relação à resiliência. E isso a gente vai ver no nosso próximo vídeo.

---

← [Proxy reverso](../m04-escalabilidade/f315-m04-a04-proxy-reverso.md) · [Proteger e ser protegido](../m05-resiliencia/f315-m05-a02-proteger-e-ser-protegido.md) →
