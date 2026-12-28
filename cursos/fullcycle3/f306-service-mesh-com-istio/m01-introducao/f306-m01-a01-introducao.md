---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Service Mesh com Istio"
modulo: "Introdução"
aula: 1
titulo: "Introdução"
duracao: "06:47"
status: transcrita
conteudo_id: 7024
video_id: "9b5d82d0-2d1f-46fc-a17d-fbbcce70a98c"
temas: []
---

# Introdução

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Service Mesh com Istio](../f306-service-mesh-com-istio.md) › [Introdução](f306-m01-introducao.md)

[O mundo distribuído](../m01-introducao/f306-m01-a02-o-mundo-distribuido.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Seja muito bem-vindo e muito bem-vinda a mais um módulo aqui no nosso curso. E eu estou realmente empolgado com esse módulo, porque hoje você vai iniciar uma jornada extremamente fantástica no mundo da Service Mesh, ou Malha de Serviços, utilizando uma ferramenta extremamente poderosa chamada Istio. Eu sei que muita gente que nesse momento está fazendo esse módulo, talvez nunca tenha ouvido falar em Service Mesh, e principalmente nunca tenha ouvido falar em Istio. Mas saiba que, num ambiente cada dia mais distribuído, você precisa de recursos, você precisa de artefatos, você precisa de ferramentas para você consiga criar regras muito mais claras de como, quando e de que forma as aplicações vão se comunicar, como está acontecendo todo esse tráfego na rede e, principalmente, como você consegue monitorar tudo isso. Então, quando a gente fala de Service Mesh, você vai conseguir entender como uma Malha de Serviços, ou seja, serviços se comunicando integrados para lá e para cá, eles podem ser monitorados, eles podem ser mudados de forma geral, o seu comportamento, de acordo com requisitos que nós podemos agora fazer isso de mais alto nível. Antigamente, todas as vezes que a gente precisava trocar algum requisito,

**[01:41]** sei lá, um timeout, tempo de falha, quantidade de retries que uma aplicação vai fazer, rate limiting, etc, a gente tem que fazer tudo isso na mão, no código. E se a gente precisasse mudar qualquer coisa, tem que fazer, tem que alterar o código e tudo mais. O mais louco de tudo isso é que, cada dia mais, a gente precisa de algo que a gente chama de observabilidade. A gente precisa coletar logs, a gente precisa coletar métricas, a gente precisa ter rastreabilidade para que nós possamos entender aonde está o problema que está acontecendo ali na aplicação, para que a gente consiga resolver isso da forma mais rápida possível. Quando a gente está trabalhando com Service Mesh, quando a gente for trabalhar com Istio, você vai perceber que o Istio vai facilitar muito, mas muito a nossa vida em relação a uma série de fatores que, realmente, fazer isso na mão daria muito trabalho. Além disso, todas essas informações que estão acontecendo entre a comunicação, entre todos os nossos sistemas, elas vão poder ser monitoradas. E, ao mesmo tempo, como a gente consegue monitorar esses dados, a gente consegue modificar o comportamento dessa comunicação de acordo com o que a gente precisar, de acordo com os requisitos do negócio, inclusive. Uma coisa muito interessante, que eu estou realmente muito feliz de poder trabalhar só com Istio, é porque a gente vai rodar o Istio em cima do Kubernetes. Então, se você já trabalhou, teve a sua experiência

**[03:25]** com o Kubernetes, fez o nosso módulo do curso de Kubernetes, você vai entender como o Istio cai ali como uma luva em cima do Kubernetes e vai nos ajudar cada vez mais a conseguir deixar o Kubernetes mais poderoso, para que a gente consiga tirar resultados a cada dia mais fantásticos. Agora, um ponto importante aqui que eu quero dizer para você, para a gente controlar todas as nossas expectativas. O Istio, da mesma forma como o Kubernetes é, são sistemas extremamente complexos, extensíveis, e ele consegue ir muito a fundo em determinadas coisas. E o nosso objetivo aqui não é te dar um curso de Istio para você saber o milímetro do milímetro do milímetro do Istio. A nossa ideia é conseguir te dar uma base para que, em qualquer lugar que você for trabalhar, você consiga saber e entender o que é uma service mesh, quais são os principais recursos, como que eu consigo monitorar, como que eu consigo modificar, principalmente, os comportamentos que nós desenvolvedores trabalhamos no dia a dia. Logo, esse curso não é um curso focado de Istio para quem trabalha necessariamente com infraestrutura, mas ele é um curso muito mais focado na visão geral de como que o Istio funciona. Obviamente, vai ter muita, mas muita mão na massa mesmo, mas o grande ponto é que a gente tem aquela leveza e,

**[05:07]** entre aspas, parcialidade para a gente mandar isso para o mundo do desenvolvimento. Legal? Afinal de contas, todo mundo aqui a gente espera conseguir tornar você a cada dia mais um full-cycle developer. Maravilha? De qualquer forma, se você é uma pessoa que está bastante ligada à infraestrutura, saiba também que esse curso vai te ajudar demais, porque você vai ter ali as principais características, as principais features que, no dia a dia, vão fazer muita diferença para todo mundo que vai trabalhar, principalmente, com aplicações distribuídas. E, novamente, eu falo para vocês, o Istio, a parte de Service Mesh, ela veio em um contexto de quando nós temos, no final das contas, muitas aplicações rodando, muitos micro-serviços rodando e chega um momento que é difícil a gente controlar o comportamento de todos esses caras. E é aí que a gente vai conseguir tirar o máximo do poder que o Istio vai nos trazer. E, falando em contexto e entendendo um pouco mais sobre toda essa história de micro-serviços e etc, o que eu quero fazer?

**[06:20]** Eu quero fazer com que, no nosso próximo vídeo, você tenha uma visão geral do que eu estou falando, para você entender os nossos principais desafios, para, dali, a gente entender como que o Istio consegue resolver grande parte deles. Beleza? Então, vamos lá para o nosso próximo vídeo, seja muito bem-vindo a este nosso módulo, saiba que eu estou extremamente empolgado e eu não tenho dúvidas que você vai curtir demais. Um abraço para você!

---

[O mundo distribuído](../m01-introducao/f306-m01-a02-o-mundo-distribuido.md) →
