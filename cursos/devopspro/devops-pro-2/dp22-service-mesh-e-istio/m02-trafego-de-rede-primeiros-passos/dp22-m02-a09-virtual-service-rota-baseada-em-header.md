---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Service Mesh e Istio"
modulo: "Tráfego de Rede - Primeiros Passos"
aula: 9
titulo: "Virtual Service - Rota Baseada em Header"
duracao: "09:34"
status: transcrita
conteudo_id: 1400
video_id: "750ca539-442e-4474-89a3-934c28194379"
temas: []
---

# Virtual Service - Rota Baseada em Header

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Service Mesh e Istio](../dp22-service-mesh-e-istio.md) › [Tráfego de Rede - Primeiros Passos](dp22-m02-trafego-de-rede-primeiros-passos.md)

← [Virtual Service - Rota Baseada em Path](../m02-trafego-de-rede-primeiros-passos/dp22-m02-a08-virtual-service-rota-baseada-em-path.md) · [Gateway](../m02-trafego-de-rede-primeiros-passos/dp22-m02-a10-gateway.md) →

## Transcrição

**[00:00]** Agora então vamos para a nossa terceira forma de definir as nossas regras de rota utilizando o Virtual Service, que é fazendo a verificação pelo header. O header é um conjunto de elementos chave-valor que tem dentro do protocolo HTTP. Então quando eu faço uma requisição e eu coloco o endereço e faço uma chamada para uma página ou para uma API, eu vou ter o endereço, o host, vou ter o caminho, o path que nós vimos anteriormente, e eu também dentro do protocolo HTTP eu tenho esses elementos chave valor que vão ser os headers e eu consigo comparar também valores que vão estar ali nos headers e se bater ali exatamente ou se a regra ali baseada no math bater eu vou fazer o redirecionamento ali para a rota declarada e aí eu posso colocar vários destinos então aqui eu tenho um outro exemplo de virtual service que eu além das urls da regra de url e a regra default eu coloquei aqui também a regra baseada aqui no header então aqui em cima é a mesma coisa certo e eu agora tenho uma nova regra aqui de roteamento baseado na header x version ou seja x version e aí eu coloquei aqui três regras de match, certo? Eu coloquei aqui, ó, match headers igual a version x, x version ou x version, enfim, exact v1, ou seja, aqui, diferente lá do prefix, o que que eu fiz? Eu coloquei um valor

**[01:56]** exato, ou seja, a correspondência precisa ser exata, precisa ser igual a V1, senão ele não vai pegar aqui, não vai bater verdadeiro, e aí ele não vai redirecionar aqui para essa rota. Então, aqui nada mais nada menos do que uma alteração aqui no match ao invés de colocar o R.I. eu coloquei aqui o headers Fabrício dá para combinar aqui os dois colocar o R.I. e o headers? pode inclusive fica aí como exercício você colocar essas regras em conjunto colocar o R.I. e colocar o header junto para você exercitar ainda mais. Então, para bater nessa regra aqui, eu vou ter que adicionar no meu protocolo HTTP, quando eu fizer a requisição, colocar aqui o xversion igual a v1. Senão, ele também não vai pegar essa regra e ele não vai funcionar. Ele vai vir direto aqui para a regra default. Então, vamos testar esse cara? Eu vou vir aqui, cubectl.

**[03:01]** apply, menos F, virtual service, apply, configurou. Vamos dar uma olhada aqui agora. Eu vou voltar lá para o meu terminal, com o meu pod, e eu vou fazer primeiro esse teste aqui. Eu vou executar um call, uma chamada, HTTP, como eu já fiz aqui antes. Vou colocar aqui, reviews, aqui, 9080, barra reviews barra 0 ok e aí eu vou executar ela ele vai bater no v3 ele vai bater no v1 ele vai bater no v2 e por aí vai porque eu não coloquei o header eu não coloquei ali o x version ou x version e ele tá batendo aqui na minha regra padrão na minha regra default porque não tem nada e aí vai fazer aqui o balanceamento pelo peso agora vamos lá vamos voltar aqui e vamos colocar esse header eu vou vir aqui na minha requisição e eu vou fazer o seguinte eu vou adicionar aqui o x version v1 dessa forma aqui vamos ver o que vai acontecer olha lá ele bateu no v1 ele bateu ali no v1 se eu vir aqui ó lá mesma coisa Ele vai sempre...

**[04:28]** no V1, vai bater sempre no V1. Por quê? Por conta do header. Se eu alterar aqui agora de V1, eu colocar aqui o V2, olha lá, Reviews V2, Reviews V2, Reviews V2. Se eu colocar aqui, ó, V3, mesma coisa, ele vai funcionar, ele vai direto pro V3. Ou eu posso vir aqui e colocar o seguinte, posso botar também a URL. Eu mantive também a regra de URL. Se eu tirasse, aí ele só ia funcionar com o header. Posso vir aqui, ó. Posso fazer esse teste. Aqui, ó. Aqui é a parte do header, ou melhor, do URL, da URI. Vou comentar aqui, rapidinho. E aí, eu aplico. Se eu vir aqui agora, o version, olha lá.

**[05:23]** Pouco importa lá, e vai pro V1. E aí se eu colocar aqui ó, V3. V4. V4 não, V2. E por aí vai. Por quê? Porque como eu não tenho ali a regra... Ih, não. Fiz errado. Esquece. Eu botei aqui o... Na verdade eu apaguei a URL. Apaguei ali a URL. Deixa eu botar aqui a URL. Vamos lá. barra v1 a lá ele não vai responder com nada aí não vai responder aí em nada eu posso inclusive tirar aqui agora o header de novo deixa eu botar aqui vou tirar o header não acabei confundindo aqui na verdade eu tinha tirado aqui essa rota mas vamos tirar aqui agora o header e aí eu vou aplicar esse cara de novo na beleza a lá agora sim executo ele vai no v1 depois ele vai em algum momento a v2 v3 e por aí vai porque ele tá batendo na rota default né porque eu tirei aqui a regra baseada no header certo então é legal você se atentar em relação a o que você pode fazer as combinações que você pode fazer porque cada um deles vai ter ali utilidades diferentes. Aqui no caso, o roteamento baseado no header, onde eu trabalho aqui com o cabeçalho HTTP, aqui no caso a gente utilizou o X-Version, mas pode ser qualquer um, pode ser algum existente que você vai colocar pela sua aplicação, que a sua aplicação vai inserir, ou também já existente, como por exemplo o Application Type, o retorno,

**[07:16]** Você pode analisar no header. Eu tenho informações em relação ao navegador, se eu estou trabalhando com uma aplicação mobile ou não. E aí você pode direcionar para um serviço que vai tratar de uma forma melhor. Tem diversas formas de você trabalhar aqui com o header, certo? E aí, onde é que você vai utilizar esse cara? Principalmente quando você estiver trabalhando com Feature Flags, porque você consegue na sua aplicação inserir o header com a regra que vai habilitar aquela Feature Flag, ou também quando você estiver trabalhando com o teste AB. o exemplo que eu acabei de falar. Você pode testar, por exemplo, uma funcionalidade que só vai ter efetividade, que só vai funcionar em aplicação móvel. Você pode verificar lá pelo header qual foi o navegador, se foi num dispositivo móvel que foi chamado ou se foi num desktop. Então, cara, dá pra fazer muita coisa aqui com o header, não só com o header, mas com todos os recursos que nós vimos aqui até agora para fazer esse controle de navegação. Agora, tem um ponto muito importante.

**[08:28]** Até esse momento que a gente está aqui trabalhando, vendo esse redirecionamento todo, eu estou utilizando aqui esse pod dentro do meu cluster Kubernetes para poder acessar ali a aplicação Reviews, para poder fazer a chamada no Reviews. Por quê? Porque a minha malha de serviço, vou voltar aqui no diagrama, a minha malha de serviço não está fechada. Eu não tenho ali a minha malha criada de ponta a ponta. Eu só tenho aqui ela interna por conta do Virtual Service e do Destination Rule. Se eu quiser acessar de forma externa, eu vou acessar fora da minha malha de serviço.

**[09:18]** Para colocar esse fluxo de ponta a ponta, desde a minha borda, eu preciso utilizar o ingress gateway, o gateway de entrada. Então, é o próximo item que nós vamos ver no próximo vídeo.

---

← [Virtual Service - Rota Baseada em Path](../m02-trafego-de-rede-primeiros-passos/dp22-m02-a08-virtual-service-rota-baseada-em-path.md) · [Gateway](../m02-trafego-de-rede-primeiros-passos/dp22-m02-a10-gateway.md) →
