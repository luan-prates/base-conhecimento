---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Design Patterns na Prática - Gang of Four e Aplicações Reais"
modulo: "Padrões criacionais"
aula: 5
titulo: "Factory Method"
duracao: "08:25"
status: transcrita
conteudo_id: 15618
video_id: "3b8174e7-dab7-463e-8748-d76249b876b1"
temas: []
---

# Factory Method

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Design Patterns na Prática - Gang of Four e Aplicações Reais](../f414-design-patterns-na-pratica-gang-of-four-e.md) › [Padrões criacionais](f414-m02-padroes-criacionais.md)

← [Trabalhando com Singleton e ServiceLocator](../m02-padroes-criacionais/f414-m02-a04-trabalhando-com-singleton-e-servicelocator.md) · [Implementação sem Factory Method](../m02-padroes-criacionais/f414-m02-a06-implementacao-sem-factory-method.md) →

## Transcrição

**[00:00]** Bom, pessoal, chegou agora da gente falar de um outro padrão chamado Factor Method, tá? E esse padrão, ele é muito interessante, mas ele gera confusão em muitas pessoas. Por quê? Porque o padrão Factor Method não tem nada a ver, na realidade, com um padrão que, na realidade, não é nenhum padrão oficial que, normalmente, o pessoal chama de Factory apenas, ou Simple Factory, tá? Na realidade, quando a gente fala em Factory ou Simple Factory, é uma forma um pouquinho mais fácil e simples de criar algo que vai fabricar objetos, tá? Mas lembre-se, Factory Method é diferente de Factory ou Simple Factory, tá bom? Então, hoje a gente está falando especificamente de Factory Method, tá?

**[00:48]** Agora, vamos entender o porquê esse Factory Method existe, né? E como que ele resolve esses tipos de problemas. Então, o ponto é o seguinte, quando a gente está falando em criação de objetos, existem objetos que às vezes eles são um pouco mais complexos, mas também existem esses objetos que às vezes são um pouco mais complexos, mas também existem esses objetos que às vezes podem ter implementações que mudem ao longo do tempo e faz com que a gente gere um problema muito grande na hora de manter o nosso código. Como assim? Vamos imaginar que a gente tem um objeto chamado x. Esse objeto x tem alguns parâmetros de entrada, a gente tem que fazer algumas configurações para a gente conseguir instanciar esse objeto. Mas até então tudo bem, eu vou dar um new no objeto, vou criar e eu tenho todas as minhas regrinhas para eu criar esse objeto.

**[01:37]** Estou feliz da vida e criei. Mas vamos imaginar que esse objeto precisa ser criado em diversos locais do meu software. Quando a gente começa a ter esse tipo de situação, as coisas começam a ficar um pouco mais complicadas de a gente manter o software. Por quê? Se em algum momento esse objeto mudar de alguma forma, ou por conta de uma refatoração, ou uma mudança forte em requisitos, ou qualquer coisa desse tipo, o que pode acontecer no meio de toda essa história, pessoal? No meio dessa história vai ser que você vai ter que sair mudando em todos os locais do seu programa onde você instancia aquele objeto em si, porque você acaba tendo a responsabilidade de fazer configurações pra criar aquele elemento, tá? Agora, o mundo seria muito melhor se você tivesse um elemento que criasse esse objeto pra você, tá? E esse camarada você poderia usar em qualquer local do seu sistema.

**[02:38]** Se esse seu objeto X mudar no final das contas, o que que vai acontecer? Você muda o objeto de criação, a classe que vai criar esse objeto, e você está feliz da vida, porque em qualquer local do seu sistema, você não teve que mudar, você muda apenas a implementação desse objeto que vai criar o seu objeto X. Esse objeto que a gente fala que vai criar o objeto X é o que a gente chama de Factor Method ou seja, é uma fábrica que vai criar e que tem todo o conhecimento necessário para fazer a construção daquele objeto então você não tem que ter mais em diferentes locais do seu programa inteligência de como criar objetos.

**[03:26]** E muitas vezes, conforme o software cresce pra caramba e o software vai ficando complexo, criação de objetos começa a virar um desafio. Claro que nos dias de hoje a gente já tem muitos frameworks, a gente já tem bastante coisa, frameworks de injeção de dependência, que trabalham com tudo quanto é tipo de criação de objetos, mas o ponto é que você tem que ter fundamento sólido, principalmente pra você entender como que esses sistemas de gerenciamento, né, de containers de injeção de dependência funcionam. E normalmente você vai perceber que em um momento ou outro você vai se deparar com coisas muito parecidas com esse padrão Factor que a gente está trabalhando. Então, a grande sacada é que o Factor cria uma interface para a gente ter um método Factor para fabricar objetos.

**[04:14]** Ele permite que as classes concretas que a gente vai ter implementem essa interface e a gente consegue, então, desacoplar o código que cria a classe da classe em si que tem as implementações concretas que você vai utilizar aí no dia a dia. Então, por exemplo, vou imaginar que eu tenho aqui formas de pagamento. Então eu posso ter uma classe chamada Payment Processor que vai receber uma Factory Method chamado Create Payment, tá? E o que que acontece? Eu tenho um Credit Card Processor que tem uma fábment, tá? E o que que acontece? Eu tenho um Credit Card Processor que tem uma fábrica, tá? Que vai criar formas de cartão de criação com cartão de crédito. Eu posso ter um Pix Processor onde vai ter uma classe de Factory pra criar um processador em Pix.

**[05:00]** Basicamente é isso. Mesma coisa com banco de dados. Eu posso ter um database factory onde eu vou criar uma conexão. Então eu vou precisar ter um MySQL factory, eu vou precisar ter um Postgres factory, porque cada uma dessas factories conhece os detalhes de criação das nossas conexões, tanto com MySQL quanto com Postgres, porque eles podem ter regras diferentes de criação. Mesma coisa aqui, Document Factory. Eu posso ter uma fábrica de criação de documentos onde eu tenho uma fábrica para criar documentos em PDF e eu tenho uma fábrica para criar documentos em DOCX, por exemplo. Então, essa que é a ideia principal do Factory Method. O que eu já vou adiantar aqui para vocês, tá?

**[05:46]** E o que eu não gosto muito, e aqui é a opinião minha pessoal do Wesley, tá? Muitas vezes, isso pode parecer um pouco verboso, porque para cada classe que você tiver, você vai ter que ter uma Factory para ela. E na hora que você começa a entrar nas situações, você vai tendo que ter duplicações de cada coisa. Então, se eu tenho uma classe para MySQL, eu tenho que ter uma factory para MySQL. Se eu tenho uma classe de Postgres, eu tenho que ter uma fábrica para Postgres. E aí você começa a ter um monte de fábricas no seu sistema. Então, por isso que é importante você entender. Você não precisa usar o Factory Method pra qualquer coisa que você precisa criar. Então, pense bem na hora de implementar esse camarada, principalmente o porquê.

**[06:35]** Porque senão você pode gerar complexidade e arquivos e classes desnecessárias no contexto do projeto que você tá utilizando. Então, por isso que eu recomendo, você vai ter um objeto que ele tem um nível um pouquinho maior de complexidade e essa criação desse objeto vai ser realizada em diversos locais do meu sistema, então é melhor eu centralizar a criação daquele objeto em si em uma classe que vai me permitir dar flexibilidade na criação. Fora isso, de forma geral, eu acho que se você usar isso demasiadamente, você vai gerar uma complexidade desnecessária no código. Eu, Wesley, conto nos dedos as vezes que eu tive que usar muito esse Factory Método.

**[07:21]** Já usei, sim, mas não é dos meus principais padrões criacionais que normalmente eu vejo mais casos de uso, porque quando eu tenho um caso de uso mais simples, eu posso fazer entre aspas, aquela gambiarrazinha do Simple Factory, depois a gente pode falar isso, ou se eu tenho um padrão muito complexo na criação, a gente pode falar sobre um outro padrão que a gente vai conversar, inclusive, que criação, a gente pode falar sobre um outro padrão que a gente vai conversar, inclusive, que é o builder. Então, você tem diversas opções hoje aí. Então, você tem que realmente entender onde faz sentido você utilizar o Factory Method, tá? Agora, pra gente não ficar só em falação, eu preparei dois exemplos aqui pra gente, tá? Eu tenho um exemplo onde eu tenho uma implementação sem utilizar nada de Factory Method e a gente vai entender um pouco a complexidade e depois eu tenho um outro exemplo onde a gente vai usar o Factory Method e a gente vai analisar aí os ganhos aí nesse caso, beleza?

**[08:18]** então vamos pro próximo vídeo onde a gente vai ver uma implementação sem o Factory Method, vamos nessa galera

---

← [Trabalhando com Singleton e ServiceLocator](../m02-padroes-criacionais/f414-m02-a04-trabalhando-com-singleton-e-servicelocator.md) · [Implementação sem Factory Method](../m02-padroes-criacionais/f414-m02-a06-implementacao-sem-factory-method.md) →
