---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Service Mesh com Istio"
modulo: "Introdução"
aula: 6
titulo: "Monitoramento em tempo real"
duracao: "04:27"
status: transcrita
conteudo_id: 7029
video_id: "caf42bb0-5e6e-43db-a171-437d24da1659"
temas: []
---

# Monitoramento em tempo real

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Service Mesh com Istio](../f306-service-mesh-com-istio.md) › [Introdução](f306-m01-introducao.md)

← [Arquitetura do istio](../m01-introducao/f306-m01-a05-arquitetura-do-istio.md) · [Código-fonte](../m02-codigo-fonte/f306-m02-a01-codigo-fonte.md) →

## Transcrição

**[00:00]** E uma coisa super interessante que você vai ser capaz também de fazer no final das contas, de ver na prática aqui nesse curso, é a parte de monitoramento em tempo real. Como assim Wesley? O que acontece? Uma vez que você tem todos aqueles próxios e todas aquelas coisas, você consegue ver o fluxo da informação e você consegue ver a taxa de erro que cada ponto de comunicação está acontecendo. Então, a gente vai poder, por exemplo, trabalhar com ferramentas que vão ajudar a gente durante todo esse processo. Uma dessas ferramentas, eu só queria dar uma palhinha e mostrar um print mesmo aqui pra você, pra colocar um pouquinho de água na boca, se é que dá água na boca isso, é o Kiali. Olha só que interessante galera, nesse próprio gráfico que você está olhando aqui. Esse camarada aqui, basicamente, é um mapa em tempo real de tudo que está acontecendo com uma aplicação, por exemplo. Então, se você olhar ali, a primeira ponta desse mapa, eu vou até colocar o mouse aqui, é o issue ingress gateway, ou seja, a entrada das camadas das aplicações estão caindo aqui. E quando ele cai aqui, cai numa parte de um sistema aqui, com uma versão 1. E esse sistema aqui, que ele chama de product page, o que acontece? Ele cai, faz a chamada e aqui ele cai para a versão 1 desse sistema. E está verdinho aqui, o que significa? Significa que todas as requisições que estão caindo aqui estão ok. Mas o que acontece?

**[01:42]** Ao mesmo tempo, eu estou fazendo aqui um teste com a versão 2 e um teste com a versão 3, e você vai perceber que esses testes aqui estão vermelhinhos. Significa que a gente está recebendo um alto índice de error rate, ou seja, está acontecendo o erro ali em tempo real. Então, consigo ver que o problema que está acontecendo na minha aplicação, em tempo real, nesse momento, são essas versões 2 e 3. E, provavelmente, essa rating aqui pode estar sendo impactada, isso aqui normalmente é um serviço externo, por um problema da versão 3, ou essa versão 3 até poderia estar funcionando, mas com esse cara aqui podendo dar problema, esse fluxo todo aqui pode ser comprometido também. E aqui, essa chamada aqui para a parte de detalhes, está tudo funcionando.

**[02:34]** Então, perceba, eu tenho uma aplicação, eu tenho um sistema de produtos, onde eu tenho as reviews do meu produto, eu tenho os detalhes do meu produto, mas o meu sistema de reviews aqui está dando problema, e aqui eu consigo ver a taxa de erro status 200, e a parte aqui de status 500, que a gente está tendo. E o muito bacana de tudo isso é que, eventualmente, eu posso até clicar com o botão direito aqui, e falar bloquear o tráfego pra cá. Então, todo mundo que cair aqui, ele nem tenta seguir pra frente. Então, esses tipos de solução ajudam demais, porque você consegue olhar toda a sua malha de serviços, consegue ter todo o seu mapa de serviço assim na sua frente, e você consegue ver em tempo real algo dando errado. E acredite que, quando algo começa a dar errado, ele nem fica vermelho direto, ele fica amarelo, você já começa a ver que aquele serviço está querendo cair, então você consegue tomar algumas decisões. Então, a gente vai ser capaz de construir e trabalhar em cima desses caras, e utilizar esse cara aqui pra gente conseguir tomar a melhor decisão, nos casos que a gente vai fazer de teste aí nas nossas aplicações.

**[03:51]** Maravilha? Espero que você tenha gostado do que te espera aí, e agora eu acho que a gente está pronto para começar a colocar a mão na massa, entender um pouco dos conceitos, um pouco mais de forma aprofundada, e a minha ideia é pegar os principais conceitos, as principais ferramentas que o Istio tem, explicar pra vocês o conceito, e daí a gente faz a aplicação desse conceito na prática. Então, vai ficar bem bacana da forma como nós vamos trabalhar. Maravilha? Então, um grande abraço aí pra você, tudo de bom, e bora aí seguir com Istio.

---

← [Arquitetura do istio](../m01-introducao/f306-m01-a05-arquitetura-do-istio.md) · [Código-fonte](../m02-codigo-fonte/f306-m02-a01-codigo-fonte.md) →
