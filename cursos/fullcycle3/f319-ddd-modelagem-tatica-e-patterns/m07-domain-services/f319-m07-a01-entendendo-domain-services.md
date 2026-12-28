---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "DDD: Modelagem Tática e Patterns"
modulo: "Domain Services"
aula: 1
titulo: "Entendendo Domain Services"
duracao: "12:22"
status: transcrita
conteudo_id: 7692
video_id: "95eded69-96bb-4719-9b95-f779680262f2"
temas: []
---

# Entendendo Domain Services

[Full Cycle 3.0](../../00-full-cycle-3.md) › [DDD: Modelagem Tática e Patterns](../f319-ddd-modelagem-tatica-e-patterns.md) › [Domain Services](f319-m07-domain-services.md)

← [Jest vs SWC](../m06-avancando-com-testes/f319-m06-a08-jest-vs-swc.md) · [Definindo nosso ProductService](../m07-domain-services/f319-m07-a02-definindo-nosso-productservice.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora nesse capítulo nós vamos falar de um assunto muito interessante, mas que muitas vezes pode dar uma espécie de um nó na cabeça de nós desenvolvedores e desenvolvedoras. E nós vamos falar agora sobre Domain Services e como esses camaradas conseguem nos ajudar aí no dia a dia, principalmente quando a gente está trabalhando com Domain Driven Design, falando aí mais desse lado tático. Um ponto que eu já gostaria de adiantar aqui para você é o seguinte, não confunda Domain Services com a palavra Service, que normalmente a gente utiliza para tudo no mundo do desenvolvimento.

**[00:52]** Então a gente fala que a gente tem Web Services, a gente fala que a gente tem SOAP, a gente fala que a gente tem comunicações via REST, que vai ser um serviço, a gente fala na arquitetura baseada em camadas sobre a camada de Service, a gente começa a definir muita coisa, inclusive na área de infraestrutura. Eu preciso enviar um e-mail, então isso é um Service que envia um e-mail. Então esse tipo de coisa acaba gerando um conflito muito grande quando nós vamos falar em Domain Services. Então nesse momento eu gostaria muito, mas muito mesmo, de pedir para você resetar, pelo menos por agora, na sua cabeça, tudo que você já ouviu falar sobre Services, para que não haja nenhuma confusão sobre os Domain Services que nós vamos falar agora.

**[01:52]** Maravilha? Então, vamos lá galera, o que é esse tal de Domain Services? Eu vou trazer aqui para você uma espécie, uma definição que vem no livro vermelho lá do Vernon, falando sobre Domain Services. Eu traduzi, mas está aí a referência do que está colocando. A minha versão, que eu li do livro, é em inglês, então eu dei uma traduzidinha aqui para vocês. Legal? Então essa é a versão e aqui temos a mudança em português, que é o seguinte, um serviço de domínio é uma operação sem estado que cumpre uma tarefa específica do domínio. Muitas vezes a melhor indicação de que você deve criar um serviço no modelo de domínio é quando a operação que você precisa executar parece não se encaixar como um método, em um agregado ou em um objeto de valor.

**[02:54]** Legal? Então, olha que coisa bem bacana, né? Então muitas vezes a gente precisa realizar alguma operação ali no nosso modelo de domínio, mas às vezes, realmente, você, conforme você vai ganhando experiência em trabalhar com o Domain Driven Design, você vai começar a perceber que simplesmente, às vezes, colocando um método ali na sua entidade, no seu agregado, no seu objeto de valor, o que seja, você vai perceber que a operação que você quer fazer, o método que você quer executar, acaba não fazendo sentido de estar dentro de um agregado, ou até mesmo, pode até fazer sentido, mas ele precisa de um outro agregado para conseguir realizar esse tipo de operação.

**[03:41]** Então esse aí é um indicativo que a gente precisa de um serviço de domínio, legal? E a gente tem aqui uma outra definição também, que é do livro do Eric Evans, que é a seguinte, tá? Se o processo ou transformação significativa no domínio não for uma responsabilidade natural de uma entidade ou de um objeto de valor, adicione uma operação ao modelo com uma interface autônoma declarada como um serviço. Defina a interface baseada na linguagem no modelo de domínio e certifique-se que o nome da operação faz parte da ubiquitous language, com a linguagem universal, a linguagem ubíqua, e torne o serviço sem estado.

**[04:29]** Então uma coisa aqui que a gente já pode perceber é tanto que o Evans quanto o Vernon, eles falam uma coisa importante, o serviço é sem estado, ele é stateless, a gente vai falar um pouco mais, mas guarde bem isso na cabeça. E novamente, aqui fica muito claro, se eu quero fazer uma transação, uma transformação, qualquer coisa ali que mexa no domínio e eu não consiga realizar dentro da nossa própria entidade, porque ele precisa de outras entidades, de outras operações, ou ter um acesso externo para que essa operação aconteça, a gente provavelmente precisa utilizar um serviço de domínio.

**[05:16]** Agora lembrando galera, isso é um ponto muito, mas muito importante mesmo, um serviço de domínio, ele é um serviço que ele roda na camada de domínio, nas regras de negócio, a gente não está falando em infraestrutura, a gente não está falando necessariamente de fazer o envio de um e-mail, por exemplo, a gente está falando em regras de negócio, exatamente como a gente está vendo até agora, então isso é um ponto importante. Agora, quais são essas operações, como que eu consigo perceber, por exemplo, que algo possa estar fora do lugar e que não se enquadre em nenhuma entidade?

**[06:02]** Então olha só que interessante, uma entidade, ela pode realizar, por exemplo, uma ação que vai afetar todas as entidades, então vamos imaginar ali comigo, eu tenho a minha entidade e no método dessa entidade, eu quero realizar uma operação que vai afetar essa entidade e outras entidades ao mesmo tempo, eu acho que não dá, é meio esquisito você criar um método desse jeito, até você poderia, mas pode perceber que é algo um pouco estranho. Uma outra coisa, como que eu consigo realizar uma operação em lote? Então vamos imaginar o seguinte, aqui nós temos no nosso caso, no nosso código que a gente está realizando, nós temos ali produtos, correto?

**[06:51]** E se aparecer uma situação que eu preciso fazer uma mudança no preço de todos os produtos, como que eu consigo fazer? É estranho, porque se eu tenho um produto, cada produto meu é um objeto baseado no meu agregado de produto, como que eu consigo realizar um método dentro de um objeto que afeta todos os outros objetos? Não dá, essa ideia é algo muito estranho, acaba virando muito bizarro realmente. Outra coisa interessante, imagina que você quer fazer um cálculo cujas informações constam em mais uma entidade, então vamos imaginar o seguinte, vamos imaginar que eu tenho as minhas ordens de serviço, legal? E eu quero fazer um cálculo e falar assim, olha, qual que é a média, qual que é o meu ticket médio?

**[07:44]** Como que eu consigo calcular o ticket médio que eu estou trabalhando? Como que eu consigo calcular o total que eu faturei até agora? Então se você perceber, esses dados acabam não fazendo sentido, porque como que eu vou de dentro de uma entidade conseguir calcular os dados de outras entidades? Consegue perceber que são dados algo um pouco estranho também? Então quando a gente está falando ali em domain services, normalmente você vai criar um serviço, vamos dizer, um serviço de domínio, que ele vai ser responsável por rodar essas operações. Agora tem alguns cuidados que eu gostaria muito que você prestasse atenção antes de a gente sair, colocar a mão no código e etc.

**[08:37]** Que é o seguinte, quando houver muitos domain services no seu projeto, talvez, talvez, talvez isso pode indicar que os seus agregados estão anêmicos. Como assim Wesley? O que acontece é o seguinte, uma vez que a gente começa a criar serviços de domínio, a gente fica viciado nessa parada. Então qualquer coisa a gente já começa a indicar que isso é um serviço. E daí de repente, quando você vai ver os nossos agregados, as nossas entidades, os nossos objetos de valor, você vai perceber que ali só tem getter e setter. Você vai começar a perceber que muitas das lógicas que você está colocando ali no serviço de domínio deveriam, na realidade, estar na sua entidade.

**[09:27]** Então tome muito cuidado, é um super bad smell. Se você tem um serviço de domínio com muito método, tem uma grande chance de você estar extraindo esses métodos totalmente das suas entidades e deixando tudo no serviço de domínio, o que não é legal. Beleza? E um outro ponto aqui, extremamente importante, que a gente não pode deixar de falar, que é o seguinte, domain services, eles são stateless, ou seja, eles não guardam o estado. Então o que acontece? Imagina que você tem uma função e que todas as vezes que você rodar essa função, ela apenas pega os dados de entrada e retorna o valor final e acabou.

**[10:18]** Nenhum dado fica armazenado no serviço de domínio. Inclusive, muitas vezes, os métodos do serviço de domínio são estáticos, porque você não precisa guardar atributos e os dados desses atributos ficarem armazenados no serviço de domínio para uma próxima utilização. E a gente não precisa disso, porque a ideia é que os dados realmente da nossa aplicação, dos dados de domínio, estejam nos nossos agregados. O serviço de domínio só vai executar uma operação e acabou, beleza? Então toma muito cuidado com isso. Você não vai tornar esses camaradas ali com o estado, você não vai criar.

**[11:05]** Se você criar qualquer dado no serviço de domínio que não seja stateless, ou seja, que você comece a armazenar informações no serviço de domínio, você corre muito risco do quê? De fazer com que essas informações que estão no seu serviço de domínio, elas deveriam não estar muitas vezes na onde? Dentro da sua entidade. E daí, quando você, sei lá, for persistir ou rodar alguma operação dentro da sua própria entidade, essa informação não vai estar lá, legal? Então essa que é a ideia principal aí para você quando a gente está falando de domain services. Obviamente, para deixar tudo isso um pouco mais claro, vamos colocar a mão na massa e vamos criar aqui alguns services somente para a gente conseguir consolidar esse conhecimento, legal?

**[11:56]** Mas lembrando, galera, é meio tricky, tem pegadinha nessa história. E a forma mais clara de você perceber que você vai precisar utilizar serviço de domínio é quando você vai criar um negócio e ali não faz muito sentido, realmente. E daí, o que você vai fazer? Você vai perceber que você precisa de um domain service. É isso aí, um grande abraço e até o nosso próximo vídeo.

---

← [Jest vs SWC](../m06-avancando-com-testes/f319-m06-a08-jest-vs-swc.md) · [Definindo nosso ProductService](../m07-domain-services/f319-m07-a02-definindo-nosso-productservice.md) →
