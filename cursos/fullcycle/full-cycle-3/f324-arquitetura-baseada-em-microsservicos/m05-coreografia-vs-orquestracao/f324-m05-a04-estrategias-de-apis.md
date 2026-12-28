---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Coreografia vs Orquestração"
aula: 4
titulo: "Estratégias de APIs"
duracao: "10:35"
status: transcrita
conteudo_id: 9183
video_id: "0e3447fb-dafa-475d-84d7-1f983ab00772"
temas: []
---

# Estratégias de APIs

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Coreografia vs Orquestração](f324-m05-coreografia-vs-orquestracao.md)

← [Dinâmica de Orquestração](../m05-coreografia-vs-orquestracao/f324-m05-a03-dinamica-de-orquestracao.md) · [API Composition parte-1](../m06-patterns/f324-m06-a01-api-composition-parte-1.md) →

## Transcrição

**[00:00]** Bom pessoal, nesse vídeo a gente vai falar especificamente sobre algumas estratégias que nós podemos utilizar quando nós estamos trabalhando com micro-serviços para mitigar esse resultado, o resultado da nossa estrela da morte. Então, obviamente, o que eu estou falando agora, ele está muito mais ligado sobre coreografia do que necessariamente sobre orquestração, apesar de que, sim, a gente pode trabalhar orquestração nesses nossos casos. Então o que acontece, galera?

**[00:48]** Quando a gente está trabalhando com micro-serviços, eu vou copiar isso aqui que a gente acabou de colocar aqui embaixo, quando a gente está trabalhando com micro-serviços, principalmente em coreografia, mitigação da estrela da morte, a gente pensa que no final das contas são um monte de serviços soltos que vão se chamando exaustivamente e a gente vai tendo toda aquela loucura que a gente tem. Porém, existem algumas estratégias que podem nos ajudar a dar um pouco mais de controle no meio dessa história.

**[01:35]** Então eu vou dar um exemplo aqui para vocês. Deixa eu apagar esse monte de setinhas aqui, somente para não bagunçar a cabeça de ninguém. Garantir que todo mundo está entendendo bonitinho. Vamos imaginar, na hora que eu estou aqui nesses micro-serviços, esses caras aqui estão em um contexto. O contexto que esse cara está aqui é um contexto um pouco diferente.

**[02:23]** O contexto que esse cara está aqui é um contexto de pagamentos. Esses dois micro-serviços aqui têm a ver com pagamentos e eles têm algumas URLs nas APIs. A URL na API desse cara é barra, é somente barra e a URL principal desse cara aqui é barra X. Então, o que acontece? Quando o micro-serviço dois precisa chamar esse, o que ele vai fazer? Ele vem aqui e chama o barra. Quando o micro-serviço dois precisa chamar o outro cara, ele vem aqui e chama o nosso X.

**[03:09]** Legal? Agora, se você perceber, olha só que coisa muito louca. Esse cara está num contexto. Vamos imaginar que a gente tem mais três micro-serviços aqui que estão num outro contexto. Vamos dizer que ele está num contexto de área de centro de distribuição. Então vou colocar esse num outro contexto, não importa qual contexto, só quero dar exemplo aqui para você. Legal? E esses outros três caras aqui, eles também estão num outro contexto. São independentes e tudo mais, mas eles estão em outro contexto aqui para a gente. Legal? O que acontece? Se você perceber, sabendo que esses caras estão em contextos diferentes, na prática não muda nada, porque cada um vai ficar se chamando até a gente ter esse resultado.

**[04:09]** Não muda nada. Porém, a gente pode utilizar algumas técnicas para ajudar a resolver um pouco esse problema. Qual que é essa técnica? É trabalhar com mini API gateways. Como assim mini API gateways? Olha só que interessante. Vamos imaginar que para eu conseguir falar com qualquer um desses micro-serviços, eu coloco uma API gateway aqui. Esse é um proxy que vai receber todas as minhas chamadas. E esse proxy, ele tem um mapeamento de URLs. Então vamos dizer aqui que é um API gateway barra payment.

**[04:59]** Então o que acontece agora? Quando o micro-serviço 2 quiser chamar o 1, ele não chama mais o 1. Ele vai chamar o quê? Ele vai chamar internamente na rede, barra payment, opa, fiz besteira, né? Ele vai chamar aqui, deixa eu botar a setinha aqui, ele vai chamar barra payment barra x. E o 2, ele não tem ideia, no final das contas, qual desses dois micro-serviços ele está chamando. Ele está batendo numa API gateway e a API gateway, ela faz a redistribuição das nossas URLs aqui para a gente, entendeu?

**[05:54]** Então o que acontece? A gente começa a deixar a nossa rede cada vez mais organizada. Quando ao invés de eu ver isso aqui, eu vou ver a comunicação primeiro entre contextos e depois dentro de contextos eu vejo a comunicação entre micro-serviços. Uma outra coisa legal é que por contexto eu consigo colocar regras na minha API gateway. Sei lá, eu consigo colocar um rate limit aqui, se o cara vier do contexto laranja, ele pode fazer 100 requisições por segundo, se ele vier do verde, ele pode fazer 200.

**[06:39]** Eu consigo fazer isso, eu consigo transformar as requisições. Eu consigo utilizar tudo com T, recurso que uma API gateway pode ter aqui para mim. E da mesma forma que a gente tem isso desse lado, eu posso ter isso desse lado aqui. O cara pode bater aqui no barra shipping, barra A, ele vai poder, e aí a gente vai ter essas chamadas utilizando sempre uma mini, vamos dizer aqui, uma micro API gateway aqui na frente. Legal? E agora a coisa começa a ficar muito mais organizada.

**[07:27]** Apesar de eu ter esse monte de comunicação, essa comunicação ela sempre vai acontecer através de API gateways, e aí você consegue ver os contextos, ver os microserviços através desses contextos, e você consegue limitar, você consegue ter um controle muito maior na rede. E galera, você que entende mais sobre service mesh, coisas desse tipo, isso não é uma service mesh, a gente não está falando que isso é um sidecar proxy, a gente está chamando isso aqui de API gateway mesmo, isso aqui pode ser um Kong, configurado aqui no seu Kubernetes, como se fosse um ingresso aqui, e para bater nos microserviços que você quer, a pessoa tem que bater na sua API gateway, e aqui é a mesma coisa galera, a gente tem a nossa API gateway aqui.

**[08:25]** Então galera, essa é uma forma, é uma estratégia que você pode ter para quê? Apesar de você esteja ainda trabalhando com coreografia de microserviços, você vai perceber que você vai conseguir pelo menos reduzir essa loucura, e fazer com que a comunicação agora aconteça via contextos, e depois a API gateway ela redistribui. Então essa é uma estratégia muito bacana, é uma estratégia de API basicamente, onde você consegue fazer esse agrupamento, fazer essa redistribuição, e você consegue subir isso aqui de forma totalmente stateless, você não precisa ter banco de dados para fazer isso basicamente, então isso aí acaba sendo muito mais leve, muito mais tranquilo, e você consegue enxergar a rede de uma forma muito melhor, e você acaba não atropelando e não gerando essa loucura aqui.

**[09:35]** Obviamente que conforme a rede cresça, conforme vá criando microserviços, sei lá, 20 mil microserviços, os contextos vão ser maiores, você vai ter que estudar granularidade, não tem mágica, não tem almoço grátis quando você tem muitos microserviços, mas isso aqui, pelo menos internamente na sua empresa, já faz você conseguir olhar de uma forma diferenciada na hora que você vai agrupar os microserviços, na hora que você vai botar esses caras para se comunicar, principalmente se essa comunicação for síncrona, ou seja, de A para B. Maravilha, galera! Então espero que eu tenha dado uma ideia, um norte aí para vocês, com estratégias que no final das contas acabam sendo bem simples, mas que vão conseguir te ajudar aí no dia a dia.

**[10:31]** Beleza? Um grande abraço aí para você e até o nosso próximo vídeo.

---

← [Dinâmica de Orquestração](../m05-coreografia-vs-orquestracao/f324-m05-a03-dinamica-de-orquestracao.md) · [API Composition parte-1](../m06-patterns/f324-m06-a01-api-composition-parte-1.md) →
