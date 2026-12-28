---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "DDD: Modelagem Tática e Patterns"
modulo: "Módulos"
aula: 1
titulo: "Entendendo módulos"
duracao: "12:52"
status: transcrita
conteudo_id: 7811
video_id: "cac6b585-4640-4eee-b001-70b7a0dd08c1"
temas: []
---

# Entendendo módulos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [DDD: Modelagem Tática e Patterns](../f319-ddd-modelagem-tatica-e-patterns.md) › [Módulos](f319-m10-modulos.md)

← [Implemente Domain Events de Customer](../m09-domain-events/f319-m09-a09-implemente-domain-events-de-customer.md) · [Modularizando a camada de domínio](../m10-modulos/f319-m10-a02-modularizando-a-camada-de-dominio.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora, neste capítulo, a gente vai falar sobre algo extremamente importante e que muda completamente o jogo na hora que você trabalha com o Domain Driven Design, tá? E a gente vai falar sobre os famosos módulos, tá? E de forma geral, todos nós desenvolvedores, né, a gente já tem essa pegada de modularizar as coisas, né? Eu acredito que na linguagem de programação, inclusive, que você trabalha, você já modulariza, seja por namespace, seja por solution, não interessa, né? Então, eu acho que a grande pegada aqui é como que eu consigo modularizar a minha aplicação do jeito certo, né?

**[00:54]** Do jeito certo, entre aspas, baseado nos princípios do DDD, tá? E nesse capítulo é bem interessante porque, no final das contas, a gente vai dar uma boa mexida na nossa aplicação e depois a gente vai ter uma ideia de antes e depois e, principalmente, o que vai fazer mais sentido, o que você mais gosta, tá bom? Então, vamos nessa, pessoal, vamos entender o que são módulos, qual que é a pegada, né? Que, por exemplo, o Vernon dá para módulos, né? E algumas dicas que eu queria trazer aqui para você, para você seguir na hora de você modularizar a sua aplicação, legal? Então, vamos nessa, galera, vamos pensar aqui o seguinte, módulos, em um contexto de DDD, tá?

**[01:42]** Ou seja, módulos, eles podem representar muita coisa, mas quando a gente está falando especificamente módulos em DDD, os módulos, em seu modelo, servem como containers nomeados para classes de objetos de domínio que são altamente coesas entre si. O objetivo deve ser baixo acoplamento entre as classes em questão em módulos diferentes. Como os módulos usados no DDD não são compartimentos de armazenamentos anêmicos ou genéricos, também é importante nomear adequadamente os módulos.

**[02:28]** Então, aqui, galera, a gente tem uma pegada bem interessante, né? O módulo serve como um container para a gente contextualizar as coisas, isso a gente já sabe. A gente, com o módulo, a gente evita conflito de nomes, obviamente, né? Principalmente porque a gente consegue separar e evita qualquer tipo de conflito com o vendor que você vai utilizar. Mas, efetivamente, aqui, o que a gente tem que pensar é que a grande sacada é que a ideia do módulo é que ele consiga representar a sua aplicação focada no domínio da sua aplicação e não necessariamente nos tipos de objetos que você vai trabalhar.

**[03:14]** Então, vamos entender aqui algumas dicas que eu queria passar para você antes de a gente voltar aqui para o Visual Studio Code para que a gente possa pensar um pouquinho nos nossos módulos. Então, vamos lá, galera. Seguinte, módulos. Primeira coisa, todo módulo deve respeitar a linguagem universal, ou seja, a nossa linguagem umbíqua. Quando a gente está criando a nossa aplicação com o DDD, a nossa aplicação já tem que respeitar a linguagem umbíqua. E, obviamente, quando nós estamos criando os nossos módulos, esses módulos têm que gritar para a gente a linguagem umbíqua. Todo mundo que for acessar os nossos módulos, as nossas aplicações e tudo mais, tem que entender de cara o que cada parte da aplicação representa.

**[04:09]** E uma coisa bem interessante aqui é o seguinte, quando a gente está falando em representar claramente o domínio, é a gente conseguir olhar e entender o domínio, mas não o nome da aplicação. Nossa, Wesley, agora eu não entendi nada. Vamos lá. Vamos imaginar que eu tenho a minha empresa chamada Full Cycle. Na realidade, a minha empresa é chamada Code Education. Então, eu tinha uma empresa chamada Code Education e tudo que eu criava lá, eu colocava um módulo de Code Education XPTO, Code Product, Code isso, Code aquilo. Inclusive, a gente tem coisas assim aqui.

**[04:55]** Observação, a gente tem que melhorar em DDD em alguns aspectos, coisas que a gente fez em 2013 e etc. Agora é o seguinte, o nome da minha empresa mudou. Agora se chama Full Cycle. Agora você consegue perceber que internamente, para as pessoas que trabalham com os meus micro serviços, o contexto é o mesmo, o bounded context é o mesmo, só mudou o nome da empresa. Então, se você perceber bem, o meu módulo não tem que representar o nome necessariamente do seu projeto, da sua marca e etc. Ele tem que representar o bounded context que ele está e ele tem que representar de forma geral o que a gente está fazendo quando a gente desenvolve.

**[05:46]** Ou seja, a nossa aplicação tem que gritar no que ela faz. Então, esse é um ponto importante. Outro ponto importante é o seguinte, a gente vai tentar desacoplar ao máximo quando a gente está trabalhando com módulo. Ou seja, a gente vai tentar deixar o módulo o mais independente possível do outro. Porém, você vai perceber que de forma geral é quase impossível na maioria das vezes. Por quê? Porque às vezes a gente tem agregados que dependem um do outro, mas não necessariamente eles precisam estar juntos. E aí, nesse caso, a gente tem uma dependência um do outro. Eventualmente, a gente pode diminuir essa dependência trabalhando com interfaces, mas mesmo assim é muito complicado.

**[06:42]** Um ou mais agregados devem estar juntos somente se fazem sentido. Então, o que acontece? Uma das formas que vai te indicar muito bem na hora que você for dividir os seus módulos são os seus próprios agregados. Quando você olha o nosso agregado de order, a gente consegue ver que tudo referente à ordem pode estar junto. Ali faz sentido. Então, eu posso criar um módulo focado só na parte de order que vai fazer sentido para mim. E todos os agregados, todas as entidades, objetos de valor, etc., que têm ligação com ordem, podem estar juntos. Porém, o que acontece? Existem agregados que normalmente um faz referência para o outro.

**[07:31]** Normalmente, quando a gente vê essa referência acontecendo, não necessariamente eles têm que estar juntos no mesmo módulo. Por exemplo, no nosso próprio caso aqui, onde a gente tem product, customer e order. O order, onde a gente tem order, ordem e item, a gente tem um monte de coisa referente à ordem, eles podem estar juntos. Agora, faz sentido o customer estar dentro de order? Poderia fazer, mas o customer também pode ser utilizado em algum outro contexto. Então, eventualmente, talvez o customer não deva estar dentro desse módulo. Então, perceba, galera, não tem uma matemática exata. O grande ponto é que quando nós devemos olharmos para a nossa aplicação, ela tem que gritar, ela tem que fazer muito sentido na hora que a gente for trabalhar.

**[08:22]** Um outro ponto importante aqui é o seguinte, o Vernon inclusive dá alguns exemplos. Imagina que você tem uma cozinha, e na hora que você vai chegar na cozinha, tem ali vidro. Utensílios de vidro. E daí você abre, tem o seu copo, tem algumas bandejas, tem xícaras, e tudo aquilo ali é de vidro. Aí você olha ali e está escrito em uma outra gaveta, porcelana. E daí você vê que tem xícaras de porcelana, pratos de porcelana. E daí você olha ali e vê metal. Aí o que acontece?

**[09:08]** Você vai ver que você tem colher, você tem aquela hélice que a gente usa ali no liquidificador. A gente começa a perceber que essa divisão por tipo de objeto acaba não fazendo sentido quando a gente acaba trabalhando. Por quê? Porque isso não grita a linguagem ubíqua do meu sistema. Com módulos, e quando isso faz sentido estar dentro de um módulo, aquilo ali acaba gritando porque começa a fazer muito sentido para a gente. Então, todas as vezes que a gente pensar em módulos, a gente vai modularizar, não pensando no tipo de objeto, mas modularizar pensando no domínio, no subdomínio, no contexto que esse camarada faz parte.

**[10:00]** Lembrando o seguinte, galera. Toda vez que a gente estiver falando em um módulo, normalmente a modularização começa no bounded context. Então vamos imaginar que eu tenho um bounded context de checkout. Dentro do checkout eu tenho o meu módulo de order, eu tenho o meu módulo de produto, eu tenho o meu módulo de cliente. Já no meu bounded context de suporte, eu tenho o meu módulo de ticket, eu tenho o meu módulo de users, ou de clientes, ou qualquer coisa desse tipo. Então perceba, inclusive os nomes podem mudar.

**[10:45]** Então, por exemplo, num módulo, num bounded context, eu chamo o cara de cliente, porque aquele departamento chama de cliente, chama de cliente. No outro departamento, a gente chama esse cara de customer, mas eles representam o mesmo indivíduo ali para a gente. Então perceba como o nome faz diferença na hora que a gente vai modularizar. Um outro ponto aqui que você deve pensar é o seguinte, tudo isso que a gente está falando tem a ver com domínio. A gente tem a ver com o domínio da nossa aplicação. Então faz sentido realmente na hora que eu estou modelando o meu domínio, eu fazer essa divisão por módulos.

**[11:33]** Mas e quando eu estiver na camada de aplicação? E quando eu estiver na camada de infraestrutura? E quando eu estiver na camada de apresentação? O que acontece nesse momento? Nesse ponto, você pode modularizar também utilizando a mesma regra que você trabalha nessas infraestruturas, nessas outras camadas que não são a camada de domínio para ficar mais fácil você conseguir fazer essa correlação. Legal? Então essa aí é uma sacada. Então sempre pense, bounded context, depois de bounded context, você vai pensar em módulos. Então isso aí é um ponto importante.

**[12:19]** E olha só que interessante, se você começar a pensar em um bounded context para um microserviço, você vai perceber que um microserviço é um conjunto de módulos que vão fazer sentido para você trabalhar. Olha só que interessante. Então o que a gente vai fazer? A gente vai dar uma pequena refatorada, basicamente ajustar as pastas do nosso sistema exatamente para a gente conseguir pensar nessa ideia de módulos. Beleza? Então é isso aí, galera. Um grande abraço e vamos aí para a prática.

---

← [Implemente Domain Events de Customer](../m09-domain-events/f319-m09-a09-implemente-domain-events-de-customer.md) · [Modularizando a camada de domínio](../m10-modulos/f319-m10-a02-modularizando-a-camada-de-dominio.md) →
