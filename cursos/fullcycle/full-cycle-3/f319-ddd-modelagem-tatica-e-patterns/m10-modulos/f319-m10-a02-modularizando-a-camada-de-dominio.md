---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "DDD: Modelagem Tática e Patterns"
modulo: "Módulos"
aula: 2
titulo: "Modularizando a camada de domínio"
duracao: "16:29"
status: transcrita
conteudo_id: 7812
video_id: "38d6ca60-f5e4-46ba-bf18-9ba15b2dc682"
temas: []
---

# Modularizando a camada de domínio

[Full Cycle 3.0](../../00-full-cycle-3.md) › [DDD: Modelagem Tática e Patterns](../f319-ddd-modelagem-tatica-e-patterns.md) › [Módulos](f319-m10-modulos.md)

← [Entendendo módulos](../m10-modulos/f319-m10-a01-entendendo-modulos.md) · [Modularizando a camada de infraestrutura](../m10-modulos/f319-m10-a03-modularizando-a-camada-de-infraestrutura.md) →

## Transcrição

**[00:00]** Bom pessoal, aqui na tela do meu computador, vamos agora pensar nessa modularização, vamos pensar nessa arquitetura que grita pra gente e que fundamentalmente ela grita pra gente a linguagem Ubiquo. Uma das coisas que a gente está pensando aqui é o seguinte, pra mim a gente está claramente num bounded context focado na área de conclusão de venda ou qualquer coisa desse tipo. Então a partir daqui a gente vai criar os módulos diretamente, mas obviamente se eu tivesse dentro de diversos bounded contexts eu criaria o nome de um bounded context aqui pra mim, pra ficar mais fácil eu conseguir entender toda a minha aplicação.

**[00:47]** Então o que acontece? Lembra que eu falei pra vocês em relação a parte de utensílios domésticos lá? Então vamos pensar o seguinte, eu estou no domínio da aplicação, o coração da aplicação, aí eu olho entidade, mostra todas as entidades, eventos, mostra todos os eventos, repositório, mostra todos os repositórios. Se você pensar bem é a mesma coisa de eu olhar e falar, eu vejo tudo que é vidro, tudo que é porcelana, tudo que é prata, tudo que é ouro. Perceba que isso aqui não está gritando pra mim a linguagem Ubiqua que eu tenho que seguir. Então uma forma de a gente modularizar isso é o seguinte, é fazer com que nós tenhamos claramente uma linguagem Ubiqua gritando pra gente o que a gente vai fazer.

**[01:44]** Uma forma de a gente fazer isso, obviamente, a gente começa pelo bounded context, mas depois disso a gente já vai diretamente pra modelagem. E essa modelagem pode ser pensada em duas formas, uma forma é você separar o que é domínio, que é uma camada, e uma outra camada, por exemplo, infraestrutura, essa é uma forma. Ou você pode pensar no módulo que contém essas duas camadas. Nesse nosso caso aqui, galera, eu vou separar os módulos baseados nas camadas. Então, por exemplo, nesse momento aqui eu vou ter, por exemplo, um módulo de order.

**[02:30]** E esse meu módulo de order, ele vai ter tudo referente a order aqui pra mim. Mas se você pensar, lembra que eu falei pra você, o customer e o product, eles fazem parte de order. Mas eventualmente eles vão poder fazer parte de outro camarada. Então nesse caso eu vou separar esses caras aí de módulos. Dependendo da situação eu poderia colocar tudo junto, inclusive aqui. Se a nossa aplicação fosse inclusive parar por aqui, eu poderia colocar tudo dentro do mesmo módulo. Mas a nossa aplicação, eu vou imaginar que ela vai crescer, eu quero fazer realmente essa separação. Então nesse meu caso, vamos pensar o seguinte. Dentro de domínio, eu vou criar a coisa que mais faz sentido pra mim na hora que eu pensar. E uma das coisas que faz sentido aqui eu pensar, por exemplo, é a minha própria ordem.

**[03:21]** Eu tenho uma área onde eu penso em order. Ou eu tenho uma área onde eu vou pensar em finalização de compra aqui pra mim. Então vamos pensar o seguinte, já que a gente vai finalizar a compra, vamos pensar o seguinte. A gente tem a parte de checkout, legal? E na parte de checkout da minha aplicação, o que eu vou fazer? Obviamente nesse momento eu posso pegar tudo que é referente a esse cara e jogar aqui dentro. O que o checkout faz sentido? Faz sentido o order? Faz. O teste da ordem, o order item faz parte. Aqui pra mim. E só. Por quê? Porque eu vou deixar os outros caras separados em outros módulos.

**[04:10]** Então eu vou colocar aqui o checkout e vou jogar esses caras aqui pra mim. Show de bola. Então perceba agora, galera. Eu entro aqui e eu vejo todos os caras. O que mais que faz sentido aqui pra mim? Repositório. Eu tenho o repositório. Eu tenho que criar, inclusive, esse repositório. Que é o nosso order-repository.interface.ts Onde eu tenho export, default interface, order-repository interface, extends, base-repository.

**[04:56]** Aqui pra mim. Não é base-repository, é repository interface. Repository interface. Aqui pra mim. Onde eu fecho esse cara aqui. Qual que é o nome desse cara mesmo? Repositório interface, é isso? Export, default interface, repository interface. Aqui pra mim. Eu não sei, galera. Eu não lembro. Eu já acerto isso aqui pra gente. Ah, ele tem uma generic aqui, né? Onde ele recebe aqui a nossa própria order que ele tem que ter.

**[05:45]** Então, vamos pegar aqui. Eu vou pegar o meu próprio order pra eu conseguir trabalhar. Beleza. Então, o que que acontece aqui, galera? Eu vou pegar esse order-repository interface e eu vou jogar esse cara dentro do meu checkout. Legal? Fez mais sentido agora, né? Essa parada toda aqui tá dentro do meu checkout. O que mais? Eu tenho eventos de order aqui? Não tenho. Beleza. Show de bola, galera. Agora, vamos pensar. Se eu olho no meu domínio e vejo o que é checkout, pra mim já começa a fazer muito mais sentido tudo o que eu tenho referente à área de checkout, ao módulo de checkout em relação a essa minha aplicação.

**[06:30]** Legal? Agora, pensando, galera, essa parte de checkout, isso aí é um bounded context ou necessariamente é um módulo? Então, aí que é o grande ponto. Aí que a gente tem uma zona cinzenta. Vai depender de como você mudou, como você desenhou os seus bounded contexts. Por quê? Porque imagina que aqui a gente tem realmente o nosso módulo de checkout e o nosso bounded context é toda a parte de, por exemplo, vendas. Então, eu posso ter uma área de sales e dentro da parte de sales eu tenho um módulo de checkout.

**[07:15]** Isso pode acontecer. Então, eventualmente, eu posso trabalhar dessa forma. Ou eu tenho um bounded context de checkout e dentro do checkout eu tenho um módulo de order para ordens e serviços. Então, perceba que tudo isso depende de como eu vou desenhar esse camarada aqui para mim. Agora, nesse caso aqui, realmente fica mais organizado para mim eu separar o que é agregado, o que é interface, o que é repositório ou qualquer coisa desse tipo. Então, nesse caso aqui, agora para mim faz sentido que eu posso colocar o que é entidade e eu posso jogar as minhas entidades aqui dentro. Legal?

**[08:05]** A outra coisa, eu posso aqui dentro jogar o que é repositório para mim e não tem problema nenhum. Obviamente que a gente vai ter que fazer um ajuste e tal Outra coisa que eu posso ter aqui serviço, né? Eu posso ter checkout serviço onde eu posso pegar, onde eu tenho esse meu order serviço e eu posso transplantar esse cara aqui para mim. Legal? Então, galera, se a gente chegar agora aqui e olhar tudo que tem checkout começa a fazer mais sentido, né? Imagina que você abre uma gaveta onde tem talheres.

**[08:53]** Aí tem uma parte para faca, tem uma parte para garfo, tem uma parte para colher. É mais ou menos isso que a gente está fazendo. A gente não está separando, a gente está separando em tipos agora mas dentro de um container específico que faz sentido para a gente. Legal? Agora vamos fazer a mesma coisa aqui tanto com o customer quanto com a parte de product. Então vamos rapidamente na parte de product aqui para a gente. Então eu vou aqui em product, tá? E dentro dessa parte de product eu vou ter a minha entidade de product, eu vou ter o meu serviço de product, eu vou ter o meu eventos de product e dentro de eventos eu vou ter o meu handler de product.

**[09:44]** Legal? E dentro de product eu vou ter o meu repositório de product. Então agora aqui o que eu vou fazer? Eu vou pegar esses meus serviços e vou jogar aqui dentro de product. Legal? Maravilha! Agora o que vai acontecer? Eu tenho dentro de product agora, vamos lá, serviço acabou, eu vou em repositório. Então eu tenho o product repository aqui para mim. Então eu vou jogar esse camarada dentro do repositório que faz sentido aqui para mim de repositório.

**[10:29]** Vamos ver aqui se eu não criei nenhum cara errado. Aqui, product, vou chamar de repository aqui dentro e eu vou jogar o meu product repositório aqui dentro. Começa a fazer mais sentido agora aqui para mim. Mesma coisa, então eu tenho serviço, ah, esse repositório que eu criei errado naquela hora, né? Então o que acontece? Agora eu tenho o serviço, eu tenho o repositório, agora eu tenho a parte de eventos, né? Então esse serviço eu não tenho mais, eu não preciso mais dessa pasta serviço e agora eu vou para eventos. Então em eventos eu tenho o product, dentro de product eu tenho o handler aqui para mim.

**[11:14]** Então eu vou jogar aqui esse cara aqui dentro de event para fazer mais sentido aqui para mim. Eu dou um yes para o Visual Studio acertar meus endereços, tá? E, beleza, o que mais eu tenho agora em relação a product? Eu acho que eu não tenho mais nada, né? O evento está em branco aqui para mim. Show de bola! Como tudo que é referente a evento aqui está compartilhado, o que eu posso fazer? Eu posso chegar aqui no domain e colocar essa minha pasta shared aqui no meu domain. Legal?

**[11:59]** E olha só que interessante, tudo que está aqui está referente ao meu evento. Então o que eu vou fazer? Eu vou criar uma pasta aqui para mim, event, vou jogar tudo que é de evento aqui dentro e aqui dentro eu vou criar uma outra pasta chamada repository porque a gente tem aqui no nosso repository uma interface em comum, certo? Que é o repository interface, que é a nossa interface básica. Legal? Então agora eu tenho a parte compartilhada, eu tenho o meu checkout, eu tenho o meu product com o meu evento, com o meu repositório, com o meu service e com as minhas entidades.

**[12:47]** Cadê minhas entidades agora aqui, galera? Entidades, product, aqui. Vou jogar minha entidade para cá, toda bonitona. E agora, galera, olha só, muito mais organizado, muito mais claro. Então eu chego aqui, eu tenho tudo que eu preciso em relação a product. Legal? Por último, agora aqui, o que eu vou fazer? Eu vou fazer de customer. Então eu vou criar aqui uma pasta chamada customer. Dentro de customer eu já vou criar uma pasta chamada entity e nesse caso eu vou separar o velho object da minha entidade. Então eu vou fazer o seguinte, dentro e eu vou criar uma pasta também aqui, chamada de repository.

**[13:38]** Show? Então o que eu vou fazer agora? Eu vou aqui na pasta entity geral, vou aqui em customer e vou jogar esse cara aqui dentro. Show de bola, perfeito aqui para mim. Agora eu tenho o velho object aqui dentro, né? Então cadê a nossa pasta entity que estava aqui? Meu Deus, eu fiz besteira, né? Eu joguei uma entity dentro da outra. Essa entity é aqui. Deixa eu reajustar aqui, galera. Essa entity onde eu tenho o customer vai para entity aqui. Aí!

**[14:23]** E o meu address, que é um velho object, ele vai para cá. Show de bola! Então eu tenho entity, eu tenho o velho object, o event aqui não serve mais para nada, essa entity aqui também está vazia, belezura! Então olha só, galera, eu tenho tudo que é compartilhado, ou seja, que é evento e repositório, eu tenho tudo em relação a checkout, tudo em relação a customer, tudo em relação a product, repositório, eu tenho que botar esse camarada aqui no repositório, correto.

**[15:18]** E agora, galera, começa a fazer muito mais sentido essa minha organização. Agora deixa eu só acertar alguns imports aqui, que o meu customer está reclamando dos meus imports. Então vamos lá. Beleza! O meu product também está reclamando dos meus imports. Que é esse cara aqui. Show de bola! Então olha só que interessante, galera, muito, mas muito melhor, né?

**[16:04]** Se você olhar. Então quando eu olho e quero ver o coração da minha aplicação, eu vou em domínio, eu vejo os módulos, o que é o meu módulo de checkout, o meu módulo que gerencia clientes, o meu módulo que gerencia produtos. Galera, faz muito mais sentido assim. Fala a verdade. No nosso próximo vídeo a gente vai fazer aqui com a infraestrutura e a gente tem algumas considerações. Beleza? Então vamos nessa!

---

← [Entendendo módulos](../m10-modulos/f319-m10-a01-entendendo-modulos.md) · [Modularizando a camada de infraestrutura](../m10-modulos/f319-m10-a03-modularizando-a-camada-de-infraestrutura.md) →
