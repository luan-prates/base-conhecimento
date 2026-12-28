---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Service Mesh com Istio"
modulo: "Gerenciamento de tráfego"
aula: 20
titulo: "Configurando domínios"
duracao: "09:15"
status: transcrita
conteudo_id: 7080
video_id: "520b536a-e93f-4ba4-98ff-4aa093d7f591"
temas: []
---

# Configurando domínios

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Service Mesh com Istio](../f306-service-mesh-com-istio.md) › [Gerenciamento de tráfego](f306-m04-gerenciamento-de-trafego.md)

← [Trabalhando com prefixos](../m04-gerenciamento-de-trafego/f306-m04-a19-trabalhando-com-prefixos.md)

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora que a gente entendeu que a gente consegue trabalhar com prefixos e tem muitas mais variações, depois que dá uma olhada ali na documentação do Istio, a gente tem um ponto bem interessante, que é o seguinte, como que eu consigo trabalhar com domínios, com subdomínios e tudo mais, tá? E eu lembro de eu ter falado pra vocês que na hora que a gente vai setar os hosts, né, lá no Ingress Gateway e também no Virtual Service, a gente poderia colocar um asterisco para ele receber todo o tráfego. Agora, a gente vai fazer algo um pouquinho diferente, tá? O que a gente vai fazer? Nós vamos trabalhar com subdomínios e botar essa parada pra funcionar, legal? Então, vamos fazer isso agora. Aqui no meu computador, a primeira coisa que eu quero mostrar aqui pra vocês, inclusive já deixei feita, mas eu quero mostrar, é o seguinte, eu quero trabalhar com o seguinte padrão, quando eu acessar no meu browser a.fullcycle, eu quero que ele caia ali na versão fullcycle A, né, a V1.

**[01:03]** Quando eu colocar b.fullcycle, eu quero que ele caia na versão B. Então, a primeira coisa que eu tenho que fazer, porque a gente não está trabalhando com domínio lá na internet, a gente está rodando aí basicamente na minha máquina, a gente tem que fazer uma configuração do nosso etc.hosts, tá? Eu não sei se você já conhece, eu acredito que sim, mas o etc.hosts, basicamente, a gente consegue sacanear, né, mudar o padrão do DNS de como que a resolução é feita. Então, eu consigo, por exemplo, falar que toda vez que eu acessar a.fullcycle, ele aponta para a minha própria máquina, legal? Então, isso aí é um ponto importante. Se você está usando o Windows, a URL do etc.hosts é c2./.windows/.system32/.drivers/.etc.hosts, tá?

**[01:56]** Se você está usando o Linux ou o Mac, isso aí vai ser no etc.hosts/.etc.hosts. Somente para você ver, olha como é que o meu ficou aqui, tá? Vou dar um cat. Você vai ver que eu adicionei aqui, no final do meu etc.hosts, o seguinte, ó, 127.0.0.1, né, apontando para a.fullcycle e b.fullcycle. Então, se eu acessar no meu computador a.fullcycle, ele vai mandar para o meu próprio computador, ele não vai tentar procurar algum domínio na internet que termina como fullcycle ou qualquer coisa desse tipo, legal? Tendo isso configurado, isso você tem que fazer no seu computador, um bom teste para ver se está funcionando, é você dar um ping. Se você dar um ping a.fullcycle, ele tem que apontar para a minha própria máquina.

**[02:46]** E se eu colocar b.fullcycle, ele tem que apontar também para a minha própria máquina, legal? Agora, tendo isso claro, o que eu vou fazer? Eu vou duplicar esse arquivo gateway.yml, legal? E eu vou mudar esse arquivo aqui para gateway-domain, aqui para a gente, legal? Gateway-domain. E agora, a gente vai fazer uma coisa bem interessante. Como a gente está utilizando o domínio, né, o site fullcycle, por exemplo, aqui em hosts, eu não vou colocar apenas mais asterisco, eu posso colocar asterisco.fullcycle. Qualquer coisa que vier diferente disso, não vai ser ignorado aqui pelo meu gateway, legal?

**[03:33]** Então, isso aí é um ponto importante para a gente se ligar. Segunda coisa que a gente vai ter que fazer aqui, mudar o nosso virtual service. Esse virtual service aqui, eu vou colocar o host da seguinte forma, a.fullcycle. Então, toda vez que alguém acessar qualquer coisa asterisco.fullcycle, vai cair nesse ingress gateway. E se for a.fullcycle, esse virtual service vai falar, op, está falando comigo. E agora aqui, eu vou colocar, em vez de match, eu vou colocar route. Vou botar destination aqui dentro mesmo, da forma como sempre foi, ok? E agora, eu vou fazer o seguinte, e o subset v1.

**[04:20]** Então, todo mundo que acessar a.fullcycle, vai cair no subset v1, legal? Lembrando, tá? Se eu quisesse, eu poderia fazer load balance, fazer todos os esquemas aqui, usando todas aquelas possibilidades que a gente já trabalhou antes, tá? Eu estou simplificando mais aqui para mostrar que vai cair na versão 1, tá? Agora, o que eu vou fazer? Eu vou duplicar, vou criar um outro virtual service, que não tem nada de errado, algo super comum. E esse virtual service faz o seguinte, quem acessar b.fullcycle, vai acessar o subset v2, legal? E o destination route, eu não preciso nem mexer nele, eu vou até apagar para não gerar nenhuma confusão, tá? Então, basicamente, essa é a pegada. Então, quando o cara acessar b.fullcycle, cai nesse cara, a.fullcycle cai aqui, e o meu gateway só vai responder para qualquer coisa, a.fullcycle, c.fullcycle. Vamos botar essa parada para funcionar.

**[05:21]** kubectl, caramba, toda hora eu tenho problema com isso, kubectl, apply-f, gateway, domains.yml, ele configurou o meu gateway. Ah, fiz uma besteira, galera, tem que falar. Esse virtual service é nginx-vs, e eu vou chamar esse cara aqui de vs-b, virtual service b, porque os virtual services tem que ter nome diferente. O que eu fiz aqui é, ele aplicou esse, depois reaplicou as configurações desse por cima. Então, eu tenho que mudar o nome dos virtual services, foi falha minha aqui. Então, agora, eu vou rodar isso aqui novamente. Então, agora sim, ele reconfigurou o virtual service normal, e o virtual service b, ele criou agora aqui para mim. Então, vamos ver se essa parada funciona mesmo, ou se eu só estou de conversinha para o celular. Então, eu vou acessar a.fullcycle 2.8000, e trouxe aqui para mim, fullcycle a. E agora, b.fullcycle 2.8000, fullcycle b. Perceba que em ambos os casos, eu estou usando a porta 8.000, porque a gente sabe, a porta 8.000 está bindada para o meu container. Quando eu acesso a 8.000 daqui, eu bato na 30.000 do nosso node, e o 30.000 do nosso node aponta para 80 do nosso gateway. Então, isso é um ponto importante. Wesley, e se eu tentar fazer assim, localhost 2.8000. Deixa eu atualizar, estava no cache, 404. Por que está dando 404?

**[07:08]** Porque ele não identificou nada aqui no nosso gateway, que seja, sei lá, localhost, por exemplo. Ele não achou nada que é só asterisco. Então, quando a gente acessou, ele caiu nesse gateway e falou assim, nesse gateway tem aquele localhost ou alguma coisa assim? Não. Então, não é comigo que está falando. E se não está falando comigo, não está falando com o virtual service, se não está falando com o virtual service, não está falando com destination rule, então não tem nada a ver comigo, retorna aí um 404. Já no caso de rodar esse cara aqui, não tem essa. Acessou b, ele conta, ele consta aqui no host. Então, esse gateway vai funcionar. Como esse gateway funcionou, ele vê os hosts e acaba trabalhando aqui para a gente. Então, essa é uma forma assim, absurdamente tranquila, fácil e que você pode utilizar e que definitivamente você vai usar no dia a dia quando você for trabalhar com isso, principalmente porque quando você está com o Kubernetes, com várias máquinas, você tem vários domínios, inclusive. Então, você consegue utilizar diversos domínios com um único ingress gateway, por exemplo. Ou, se você quiser, você pode criar vários gateways com vários hosts diferentes apontando para outros virtual services. Dá para fazer assim também, não tem problema. Mas, de forma geral, normalmente um gateway já resolve tudo porque ele recebe todo o tráfego e daí, de acordo com o virtual service, o virtual service fala é comigo e aí ele começa o processo de roteamento. Maravilha? Pessoal, espero que você tenha gostado realmente do

**[08:51]** que você aprendeu aqui até agora com a gente de início. Saiba que pra mim está sendo um mega, um mega prazer dar todo esse curso aí pra você, porque sem dúvidas tem muita coisa útil aí pra gente, quando a gente está falando de todo esse ecossistema que envolve containers, docker, kubernetes e também isso. Um grande abraço e é isso aí!

---

← [Trabalhando com prefixos](../m04-gerenciamento-de-trafego/f306-m04-a19-trabalhando-com-prefixos.md)
