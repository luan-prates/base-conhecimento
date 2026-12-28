---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Fundamentos da arquitetura de software"
modulo: "Escalabilidade"
aula: 1
titulo: "Escalabilidade"
duracao: "06:14"
status: transcrita
conteudo_id: 7483
video_id: "4191d4e1-77b7-4d29-b12e-79eb6b724074"
temas: []
---

# Escalabilidade

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Fundamentos da arquitetura de software](../f315-fundamentos-da-arquitetura-de-software.md) › [Escalabilidade](f315-m04-escalabilidade.md)

← [Caching vs Edge Computing](../m03-performance/f315-m03-a06-caching-vs-edge-computing.md) · [Escalando aplicações](../m04-escalabilidade/f315-m04-a02-escalando-aplicacoes.md) →

## Transcrição revisada pela plataforma

Agora vamos falar um pouquinho, de uma forma mais específica, sobre escalabilidade e entender mais sobre como isso é importante, principalmente porque há uma mistura de conceitos em relação a escalabilidade e performance, então vamos entender um pouco melhor sobre o assunto. 

O que é a escalabilidade no final das contas? Eu peguei uma definição do Elemar, ele criou “arquiteturadesoftware.online”, o site é bem legal e tem uma espécie de manual do arquiteto de software, e ele diz o seguinte: “Escalabilidade é a capacidade de sistemas suportarem o aumento (ou a redução) dos workloads incrementando (ou reduzindo) o custo em menor ou igual proporção”. Então, olha só que interessante: como eu consigo aumentar ou diminuir a minha capacidade de workloads baseado no custo? E provavelmente você vai perceber que é um custo computacional. Assim, quanto menor o custo eu aguento menos, quanto maior o custo eu aumento mais. E isso vai começar a ficar mais claro daqui para frente. 

Então, vamos entender o seguinte: escalabilidade vs performance. “Enquanto performance tem o foco em reduzir a latência e aumentar o throughput, a escalabilidade visa termos a possibilidade de aumentar ou diminuir o throughput adicionando ou removendo a capacidade computacional”. Essa é a grande pegada. Eu quero mais performance, o que eu quero fazer? Vou correr para diminuir a latência e aumentar o throughput. Se eu fizer isso, eu tenho um sistema mais performático e isso não quer dizer que eu vou ter um sistema escalável.

Agora, como eu tenho um sistema escalável? Quando eu quero ter um sistema escalável, ele visa conseguirmos aumentar e diminuir esse throughput, aumentando ou removendo a capacidade computacional. Assim, se eu quero aumentar o throughput de um sistema, eu aumento a capacidade computacional dele e eu consigo aumentar o meu throughput. Já se eu quiser reduzir a capacidade computacional, provavelmente eu vou reduzir meu throughput. Logo dá para perceber que tem uma diferença bem grande e escancarada, apesar delas terem ligação em relação à parte de performance. Portanto, quando eu estou escalando o software eu tenho escala vertical, ou seja, quando eu aumento o meu poder computacional, quanto mais memória, mais CPU, mais disco e maior velocidade em disco eu colocar, mais eu consigo escalar verticalmente o meu software. Por outro lado, eu tenho escala vertical que além de poder escalar o recurso computacional, esse recurso que eu vou escalar não está relacionado a aumentar o recurso computacional, mas sim a quantidade de máquinas em si.

Então, vamos imaginar que ao invés de eu pegar uma máquina com 64 gigas de RAM, eu posso pegar quatro máquinas com 16, por exemplo. Assim eu consigo aumentar essas máquinas de uma forma que vão me ajudar a trabalhar no dia a dia e, obviamente, eu preciso colocar algo como um proxy reverso ou load balancer na frente, ele vai fazer com que roteie essas requisições para as máquinas que eu quero para que ele balanceie isso pra mim. Logo, isso pode ser um load balancer, um proxy reverso que acaba fazendo muitas vezes o papel de um load balancer. Portanto, escala vertical, eu aumento a quantidade de recursos e escala horizontal eu aumento a quantidade de máquinas para mim, o grande ponto é quanto maior a escala, quanto maior o recurso computacional, seja ele vertical ou horizontal, mais eu estou escalando. 

O grande ponto, você vai perceber, é que trabalhar com uma escala vertical tem um problema muito grande, porque a quantidade de limite de hardware em uma máquina é complicado. Vai chegar no momento que você não vai ter uma máquina que tenha todo o poder computacional para resolver aquele seu problema. Um outro problema é o seguinte: dessa forma, você está colocando todos os ovos na mesma cesta. Por quê? Porque, se essa máquina cair, cai 100% do seu sistema. Agora, em uma escala horizontal, eu não preciso ter a melhor máquina do mundo, o que eu preciso ter são várias máquinas e se uma cair, obviamente nem todas vão ficar fora do ar nesse momento. Portanto, hoje em dia, o que é mais comum de tudo é você trabalhar com uma escala horizontal. Por outro lado, você vai perceber que para escalar horizontalmente existem algumas coisas que você vai ter que fazer no seu software para que tudo isso funcione. E a gente vai falar nisso no próximo slide.

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente vai falar um pouquinho de uma forma mais específica sobre escalabilidade. E entender mais sobre escalabilidade é importante, principalmente porque há uma mistura de conceitos em relação a escalabilidade e performance. Então vamos lá, vamos entender um pouquinho melhor essa pegada de escalabilidade. O que é escalabilidade no final das contas? Eu peguei uma definição aqui do Elemar, ele criou um site como se fosse um manual do arquiteto de software, alguma coisa desse tipo, e ele diz o seguinte, escalabilidade é a capacidade de sistemas suportarem o aumento ou redução dos workloads, incrementando ou reduzindo o custo em menor ou igual proporção.

**[01:06]** Então olha só que interessante galera, como que eu consigo aumentar ou diminuir a minha capacidade de workloads baseado no custo, e provavelmente esse custo você vai perceber que é um custo computacional. Então quanto menor o custo eu aguento menos, quanto maior o custo eu aumento mais. Isso vai começar a ficar mais claro aqui pra frente. Então vamos entender o seguinte aqui, olha só que interessante. Escalabilidade versus performance. Enquanto o performance tem o foco em reduzir a latência e aumentar o throughput, a escalabilidade visa termos a possibilidade de aumentar ou diminuir o throughput adicionando ou removendo a capacidade computacional.

**[02:02]** Essa que é a grande pegada galera. Então o que que acontece, eu quero mais performance, o que que eu quero fazer? Eu vou correr pra diminuir a latência e aumentar o throughput, se eu fizer isso eu tenho um sistema mais performático. Isso não quer dizer que eu vou ter um sistema escalável. Agora como que eu tenho um sistema escalável? Quando eu quero ter um sistema escalável ele visa o que? A gente conseguir aumentar e diminuir esse throughput, aumentando ou removendo a capacidade computacional. Então se eu quero aumentar o throughput de um sistema, eu aumento a capacidade computacional desse camarada e aí o que que acontece no final das contas, eu consigo aumentar o meu throughput.

**[02:48]** Agora se eu quiser reduzir a capacidade computacional provavelmente eu vou reduzir meu throughput. Então perceba, tem uma diferença bem grande, é escancarada apesar delas terem ligação em relação a parte de performance. Então quando eu estou escalando o software, novamente aqui eu tenho escala vertical, ou seja, quando eu aumento o meu poder computacional, ou seja, quanto mais memória, quanto mais CPU, quanto mais disco, quanto maior velocidade em disco que eu colocar, quanto mais tudo eu fizer aqui, mais eu consigo escalar verticalmente o meu software. Por outro lado eu tenho escala vertical que além de eu poder escalar o recurso computacional, esse recurso computacional que eu vou escalar não está relacionado a aumentar o recurso computacional, mas sim a quantidade, a quantidade de máquinas em si.

**[03:50]** Então vamos imaginar, ao invés de eu pegar uma máquina com 64 gigas de RAM, eu posso pegar quatro máquinas ali com 16, estou dando um exemplo. Então eu consigo aumentar essas máquinas de uma forma que vão me ajudar a trabalhar no dia a dia. E obviamente eu preciso colocar algo como um proxy reverso ou um load balancer ali na frente que ele vai fazer com que ele roteie essas requisições para as máquinas que eu quero, para que ele balanceie isso para mim. Então isso aí pode ser um load balancer, um proxy reverso que acaba fazendo muitas vezes o papel de um load balancer. Então escala vertical eu aumento a quantidade de recursos, escala horizontal eu aumento a quantidade de máquinas aqui para mim.

**[04:41]** O grande ponto é, quanto maior a escala, quanto maior o recurso computacional, seja ele vertical ou horizontal, maior mais eu estou escalando. O grande ponto e que você vai perceber é que trabalhar com escala vertical há um problema muito grande. Por quê? Porque a quantidade de limite de hardware numa máquina é complicado, vai chegar um momento que você não vai ter uma máquina que tenha todo o poder computacional para resolver aquele seu problema. Um outro problema é o seguinte, dessa forma você está colocando todos os ovos na mesma cesta.

**[05:29]** Por quê? Porque se essa máquina cair, cai 100% do seu sistema. Agora numa escala horizontal eu não preciso ter a melhor máquina do mundo, o que eu preciso ter é várias máquinas e se uma cair, obviamente nem todas vão ficar fora do ar nesse momento. Então hoje em dia o que é mais comum de tudo é você trabalhar com uma escala horizontal. Por outro lado, você vai perceber que para você escalar horizontalmente, existem algumas coisas que você vai ter que fazer aí no seu software para que tudo isso funcione. E a gente vai falar nisso nesse próximo slide aqui. Um grande abraço e até mais.

---

← [Caching vs Edge Computing](../m03-performance/f315-m03-a06-caching-vs-edge-computing.md) · [Escalando aplicações](../m04-escalabilidade/f315-m04-a02-escalando-aplicacoes.md) →
