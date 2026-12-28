---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "C4 Model"
aula: 8
titulo: "Criando principais relacionamentos"
duracao: "09:57"
status: transcrita
conteudo_id: 9390
video_id: "486293eb-fb16-4c52-94e2-dde618bccf76"
temas: []
---

# Criando principais relacionamentos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [C4 Model](f324-m07-c4-model.md)

← [Iniciando com Containers](../m07-c4-model/f324-m07-a07-iniciando-com-containers.md) · [Chamada Assíncronas](../m07-c4-model/f324-m07-a09-chamada-assincronas.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior a gente definiu os nossos principais containers, microservices e etc. Agora o que a gente sabe é que os nossos principais serviços vão ter provavelmente um banco de dados. E é por conta disso que a gente vai colocar agora aqui os bancos de dados. Inicialmente a gente vai trabalhar tudo com banco de dados relacional, porque não faz sentido nesse momento a gente querer fazer muita lambança aqui, porque senão a gente teria que entrar num outro aspecto de NoSQL, sei lá, um DynamoDB para client, para KVM e etc. Então vamos focar no relacional que vai dar conta porque a gente está querendo. Então nesse nosso caso o que eu vou fazer? Eu vou colocar um container, mas nesse caso aqui eu vou chamar de container DB, legal? E aqui eu vou colocar assim, olha só, wallet core DB, tá?

**[01:01]** Eu vou chamar esse cara aqui de wallet DB e eu vou falar que esse cara aqui é um MySQL, legal? Somente isso, show? E agora, olha só que interessante, se a gente voltar agora aqui, vamos dar uma olhada nesse cara. O que a gente tem agora? Vamos lá. Então se você perceber, eu tenho agora os meus sistemas e um banco de dados, olha só aqui, que é o nosso wallet DB. Mas pra gente ter o nosso wallet DB, esse wallet DB tem que estar relacionado aqui. Então o que eu vou fazer?

**[01:48]** Eu vou colocar aqui um relacionamento, tá? E esse meu relacionamento, ele vai relacionar o quê? O meu wallet core e o meu wallet core DB. E aqui eu vou colocar apenas aqui um uses, tá? E esse cara vai ser um MySQL driver, por exemplo. Vou colocar de uma forma simples como que a gente pode ver. Vamos ver como é que esse cara vai ficar aqui. Vamos lá, vamos lá. Olha só que interessante, tá? Então a nossa wallet core vai utilizar esse banco de dados. Perfeito! E agora o que a gente vai fazer vai ser a mesma coisa com os outros, tá? Então a gente vai ter o container DB, tá?

**[02:44]** Pro balance DB, que vai fazer a relação com o balance service e com o balance DB. Depois a gente vai ter o statement DB, que vai fazer o relacionamento com o statement service. Olha só que bacana que o nosso querido copilot aqui, ele consegue nos ajudar. E a gente tem do ACL também, né? Esse cara a gente não vai querer, eu vou colocar relacionamento, tá? Relacionamento não. Container DB, aqui payment DB, mas não é payment, né? É payment ACL DB, e ele vai fazer o relacionamento com o payment ACL. Show de bola? Então vamos ver como é que vai ficar essa parada agora aqui, meu povo, tá? Então agora a gente já está tendo os bancos de dados conectados aos nossos serviços. Olha só que interessante. Então o payment ACL vai ter o seu banco de dados, o statement microservice vai ter o seu banco de dados, tá? O balance e o wallet core também. Então basicamente o que a gente tem? A gente tem um banco de dados para cada microserviço, aqui no nosso caso.

**[04:10]** Show? Resolvemos mais esse pedaço. Mas agora o que a gente vai ter que começar a relacionar, pessoal? A gente tem que começar a entender que o nosso cliente, que no nosso caso ele vai bater numa SPA, mas eu quero chamar esse cara diretamente, porque apesar de ser uma SPA chamando, eu vou colocar como a chamada direta do cliente da pessoa para a nossa API aqui também, porque eu acho que vai ficar mais claro, inclusive, quando a gente vê. Não vai ficar SPA chamando tudo e a gente não vai conseguir entender as chamadas que vão acontecer, tá? Mas é aquela história, pessoal. Vai depender de muito como você quer interpretar aquela arquitetura ali. Só de a gente ver uma SPA, a gente entende que a SPA vai chamar todo mundo, tá? Então tem essa pegada aqui também. Mas o que eu estou querendo dizer é que a gente pode fazer alguma coisa desse tipo, tá? Aqui a gente tem o nosso cliente. Então posso fazer o seguinte, eu posso colocar que o cliente vai usar a nossa SPA com JSON, não, com HTTPS. Beleza? Então, olha só, vamos ver como é que vai acontecer agora aqui a ordem da chamada.

**[05:42]** Show? Então o nosso cliente chama a nossa SPA. Beleza? E aí, em tese, seria ou o cliente chamar os nossos payments ACL ou a nossa SPA chamando todos esses caras, tá? Honestamente, o que faz mais sentido é o nosso SPA chamar esses caras aqui, tá? Mas, se eu coloco dessa forma, eu consigo também entender que o cliente vai executar essas operações. Então, assim, depende muito de como você vai trabalhar. Além disso, um cliente ele não vai bater eventualmente direto numa SPA, ele pode cair, obviamente, numa API Gateway que vai ficar aí na frente, com serviço de service. Mas aqui é pra gente entender o que vai ter dentro desse cara aqui. Então, eu não estou preocupado com a nossa borda de chamada nesse momento. O que eu quero mostrar é que eu vou ter um cliente chamando os nossos serviços, os nossos containers aqui. Eu não estou colocando uma borda aqui, como se fosse uma API Gateway, que esse cara vai bater, tá? Só quero deixar muito claro isso, porque eu quero focar nessa, nesse camarada aqui, legal? Então, vamos lá. Para que a gente faça isso, o que eu vou fazer aqui? Eu posso colocar que o meu SPA vai usar o Wallet Core, e aqui eu vou colocar, assim, json barra https. Eu posso colocar que o meu Wallet Core, não. Eu vou

**[07:28]** colocar aqui que existe um relacionamento entre o meu SPA com o meu Balance Service. Eu posso colocar que existe um relacionamento do SPA com o Statement Service, legal? Então, isso aqui a gente já consegue ver como que essa parada vai ficando pronta aqui pra gente. Vamos lá. Olha só que interessante que já está ficando. O cliente bate na SPA, a SPA bate nesses serviços aqui. Agora, tem algumas coisas aqui que pra gente são extremamente importantes, tá? Que vai ser o seguinte, por exemplo, o cliente não vai bater direto no Payment SL. Para o cliente fazer uma transação, ele vai bater na Wallet Core, e a Wallet Core bate no Payment SL.

**[08:32]** Então, a gente tem que entender que esse fluxo, de uma forma ou de outra, ele vai acontecer. Agora, uma vez que a gente sabe isso, vai ficar alguma coisa mais ou menos desse tipo. O que eu posso colocar é que a nossa Wallet Core, ela vai chamar o Payment ACL, legal? E o Payment ACL vai chamar o Payment Gateway aqui pra gente, legal? Então, olha só que interessante, galera. Como é que está ficando bonitão aqui a nossa arquitetura utilizando os containers do C4. Vamos ver como é que ficou agora essa parada. Então, o cliente chama a nossa SPA, a SPA chama esse cara aqui, mas a minha Wallet Core, ela chama o meu Payment ACL, tá vendo? E o Payment ACL, ele tem acesso ao Payment ACL DB, mas ele chama o Payment Gateway. Entendeu como é que a coisa está ficando? Então, acredito que está ficando mais claro o que a gente está criando aqui. Agora, pessoal, no próximo vídeo, eu vou falar um pouco aqui das nossas chamadas assíncronas, tá? E daí a gente já finaliza toda essa parada aqui. Maravilha? Então, vamos nessa!

---

← [Iniciando com Containers](../m07-c4-model/f324-m07-a07-iniciando-com-containers.md) · [Chamada Assíncronas](../m07-c4-model/f324-m07-a09-chamada-assincronas.md) →
