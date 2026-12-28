---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Arquitetura Hexagonal e Clean Architecture"
modulo: "Fundamentos da Clean Architecture"
aula: 5
titulo: "DIP - Princípio da inversão de dependência"
duracao: "09:30"
status: transcrita
conteudo_id: 17342
video_id: "dff269e7-3c7b-4e7a-b6ca-57cfd34cff2f"
temas: []
---

# DIP - Princípio da inversão de dependência

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Arquitetura Hexagonal e Clean Architecture](../f417-arquitetura-hexagonal-e-clean-architecture.md) › [Fundamentos da Clean Architecture](f417-m03-fundamentos-da-clean-architecture.md)

← [A regra de dependência](../m03-fundamentos-da-clean-architecture/f417-m03-a04-a-regra-de-dependencia.md)

## Transcrição

**[00:00]** Nesta aula, nós vamos falar sobre o princípio da inversão de dependência, que é um princípio lá do Solid, cunhado pelo Robert Martin, que está presente no livro da Arquitetura Limpa. Para que nós possamos respeitar essa regra de ouro de dependência, uma das formas de fazer isso, a forma, na verdade, principal, é usar esse princípio de inversão de dependência, ou Dependency Inversion Principle. Quando nós olhamos para essa imagem, esse exemplo que está no livro, nós vemos que as nossas regras de negócio não dependem do banco de dados e não depende também da interface gráfica. Na verdade, o sentido da seta está o contrário que seria. Aqui é o nosso projeto problema, ele aponta para DB e aponta para... Não temos uma interface gráfica, mas ele fica ali dependendo exatamente da forma como ele vai apresentar as informações. Então, isso cria essa barreira que nós estamos falando, esse limite arquitetural que faz com que as mudanças tenham um limite até onde ela vai. Então, nós protegemos outras áreas do projeto, fazendo com que Aquela mudança que você faz numa área se evite de causar instabilidade em outras áreas. Esta outra imagem do livro exemplifica de forma mais próxima do que nós implementamos, mesmo no código. Nós conseguimos ver essa inversão contra o fluxo de controle.

**[01:45]** Tendo em vista que a inversão de dependência pode ser implementada sem a CleanArt Text, não é necessário. Vamos ter um cliente, imaginando que isso aqui seria um use case. Vamos considerar isso aqui ao invés. Um objeto qualquer que você quer ir contra o fluxo de controle. Vamos supor que Temos aqui um serviço implementado que vai acessar o banco de dados. Então, num fluxo natural, nós teríamos essa dependência. Mas, justamente, para não ter essa dependência, nós criamos uma interface, que é esse service, que vai determinar o contrato, do que deve ter de métodos, os dados de entrada, os resultados, Então, teremos o serviço implementado que vai respeitar esse contrato. Então, nesse momento, aqui, isso é muito categórico. Eu tenho a dependência da minha interface, mas eu inverto o controle. Porque a minha seta não aponta para a direita, ela aponta para a esquerda. Essa seta que não está aqui com esse preenchimento na ponta.

**[03:09]** Então faz com que o meu cliente não dependa mais de detalhes, não dependa mais de tecnologia ou de ferramentas. Ele aponta apenas para a interface. Então eu crio esse muro. Esse aqui é o meu limite. A minha barreira. Ele protege. Então, na verdade, quem está cruzando o limite é o meu serviço implementado através da minha interface. Quem está cruzando essa fronteira. É o contrário do que está acontecendo em um fluto de controle padrão que apontaria para a direita. Então, isso faz com que nós consigamos respeitar a regra de dependência. Porque, se fosse o caso do useCasing, ele não aponta para fora.

**[03:58]** Vou continuar apontando para dentro, porque o useCase vai depender dessa interface E pra ele não importa, ele depende do banco de dados Mas pode ser qualquer coisa, se eu quiser trocar o banco de dados ou fazer qualquer coisa assim Ele não vai se importar Mas também nós temos algo que pode passar despercebido que é esse data que está aqui, veja O serviço implementado vai acabar retornando resultados de acordo com as chamadas que são feitas. Eu tenho esse ds, que é o data structure, em que o meu use case, o meu cliente, depende dele, porque ele vai ter que acessar esses dados, mas o meu data está do lado esquerdo da fronteira. Percebeu isso?

**[04:58]** o meu serviço implementado aponta pra cá como aqui em cima também a seta vai nesse sentido, aqui também vai nesse sentido. Exatamente porque é o serviço implementado que vai ser obrigado a respeitar o contrato da interface colocando os dados necessários, fazendo com que o meu cliente não dependa de um retorno direto do serviço implementado, ele vai ter que colocar os dados ali conforme está no contrato da interface. Então me livra também de depender de dados desse serviço implementado ou até de outras coisas externas que ele esteja acessando. Então isso aqui é inversão de dependência, que inverte o fluxo de controle. Quando nós olhamos No exemplo básico do createOrderUserCase, temos o dbConnection como interface. Então, teríamos aqui uma classe, portuguese, sql, connection, que depende e vai implementar todos aqueles métodos.

**[06:22]** Aqui eu tenho a limitação, o limite da minha arquitetura. protegendo o useCase de mudanças do banco de dados se eu mudar aqui como que as carries vão trabalhar e coisas assim não vai afetar ou dificilmente vai afetar o meu useCase a não ser que eu tenha alguma mudança na interface em si que eu vi que tem que fazer uma mudança na implementação ou vou mudar a interface obviamente vai acabar afetando o meu useCase mas ele não conhece de tecnologia e além disso em cada método que eu tenho no carry, carryRun execute, eu tenho retornos que está respeitando o meu contrato, então aqui nós não vamos colocar um retorno específico do pós, vamos pôr que seja um mArray, posso retornar qualquer dado sendo um Array, então ele vai ter que respeitar isso aqui também Então, mesmo assim, eu não conheço nada desse serviço implementado, não conheço nada desses detalhes de infraestrutura. Então, assim nós invertemos a dependência. Esse princípio, ele é basilar para que você tenha uma boa implementação com orientação a objetos. A inversão de dependência, ela é uma das melhores práticas para que você Tenha camadas, limites, e vá sustentando as mudanças ao longo do tempo. Porque quando nós estamos falando de Solid, nós estamos falando de algo mais ligado a Design Patterns, a boas práticas, de...

**[08:11]** Programação orientada ao objeto. Ela deveria ser usada independente se você está trabalhando com Clean Architecture ou não. Ela pode ser usada nas estruturas que você vai criando ao longo do projeto. Uma série de bibliotecas que você tem na sua aplicação implementa esse princípio. A orientação ao objeto permite isso. Você tem uma interface e há de quem que você vai colocar ali. Inclusive o Uncle Bob até fala de linguagens mais antigas que essa questão da interface permitiu que você recompilasse somente parte do software sem ter que recompilar esse trecho aqui que depende do DB Connection. Hoje nós não temos esse problema mais, mas antes essa questão de build demorava muito tempo, gastava muito recurso porque não tínhamos recurso computacional que tem hoje. Então esse recurso Além de ter ajudado nessa época, ele muda totalmente a forma como nós desenvolvemos os nossos projetos. Então, nós vamos usar muito interfaces o tempo inteiro para ter essa inversão de dependência respeitando a regra de dependência que é a base da Clean Architecture.

---

← [A regra de dependência](../m03-fundamentos-da-clean-architecture/f417-m03-a04-a-regra-de-dependencia.md)
