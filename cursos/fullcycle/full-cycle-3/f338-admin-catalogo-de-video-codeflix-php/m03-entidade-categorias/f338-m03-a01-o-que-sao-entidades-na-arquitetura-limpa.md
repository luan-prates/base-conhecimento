---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Entidade categorias"
aula: 1
titulo: "O que são entidades na arquitetura limpa"
duracao: "05:51"
status: transcrita
conteudo_id: 7507
video_id: "7a21c350-fcaf-4246-b075-d707e9336d88"
temas: []
---

# O que são entidades na arquitetura limpa

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Entidade categorias](f338-m03-entidade-categorias.md)

← [Código-fonte](../m02-codigo-fonte/f338-m02-a01-codigo-fonte.md) · [Iniciando o ciclo de TDD entidade de categorias](../m03-entidade-categorias/f338-m03-a02-iniciando-o-ciclo-de-tdd-entidade-de-categorias.md) →

## Transcrição

**[00:00]** Nesse módulo, nós vamos, na prática, criar o coração da nossa aplicação, ou seja, a gente vai criar o nosso módulo de entidades, que é o domínio da nossa aplicação, focado justamente em resolver os problemas que a gente tem que resolver, que é justamente criar as nossas categorias, depois a gente vai criar a lógica para casting membranes, para vídeos, etc. Então, perceba, a gente vai estar trabalhando agora no coração da aplicação. Nesse momento, a gente só foca na questão de implementação, ou seja, não tem que pensar em detalhes técnicos, ou seja, qual framework eu vou utilizar, qual banco eu vou utilizar, se eu vou trabalhar com IPIs, se eu vou trabalhar com aplicação web, isso para mim, nesse momento, não importa. Todas essas decisões, a gente adia de tomá-las depois, agora a gente foca na resolução do problema. E quando a gente pensa em entidade, muita gente pensa que esse conceito de trabalhar pensando no domínio da aplicação é trazer mais complexidade, na verdade, não.

**[00:55]** Na realidade, quando você trabalha com isso na prática, em projetos grandes, que é o propósito aqui, você vai ver que, na verdade, isso traz mais simplicidade. Obviamente, se você pensar um CRUD, não faz sentido trabalhar com DBD, com CleanArc, com esses conceitos, que vai trazer um nível de complexidade inicial maior, mas, depois que você pensa em projetos maiores, isso daqui faz total sentido. E basicamente, o que é uma entidade que a gente vai trabalhar? Daqui a pouco eu vou mostrar uma imagem clássica da arquitetura limpa, para você entender exatamente em que ponto a gente está agora, mas, basicamente, entidade, você pode dá-la como, por exemplo, um substantivo dentro do seu sistema, e, por exemplo, a gente tem aqui a categoria. A categoria é um substantivo dentro do nosso sistema, então, a gente vai ter uma entidade que lida com a lógica de gestão de categoria.

**[01:46]** Então, o que a gente tem em categoria? Temos a criação, temos a edição, vamos a ela na categoria, então, todos esses recursos, todas as nossas regras de negócio, ficam aqui dentro, e não é tão bem simplesmente porque a gente pega uma class e joga ela para dentro de domínio, que é o que a gente vai trabalhar aqui, ou seja, põe um diretório, domain, resource, core, por exemplo, domain, e joga a nossa entidade ali dentro, não quer dizer que ela é uma entidade. Se ela é uma entidade, ela, por exemplo, não pode ser anêmica, porque que uma entidade é anêmica? Se eu colocar, por exemplo, apenas atributos públicos, ou seja, propriedades públicas na minha entidade, ela é anêmica, ela passa a ser um DTO, coisa que eu vou explicar depois, mas perceba que ela precisa ter vários comportamentos, por exemplo, se autovalidar, ela precisa trabalhar com tipagem bem rica, a gente tem que trabalhar com isso, e tem vários pontos, como, por exemplo, respeitar os limites arquiteturais, então, é importante que como a gente trabalha no coração da minha aplicação, eu não tenha acesso de forma alguma a camadas externas, ou seja, não posso ter acesso a minha entidade, minhas entidades não, não posso ter acesso a minhas applications, não posso ter acesso a minha camada de infra, e coisas do tipo.

**[02:55]** Ponto importante também, como a gente trabalha agora com bastante com entidade, começando pela entidade categoria, toda a entidade, ela é identificada, ou seja, identificada pelo ID, toda a nossa entidade tem um ID, então, por mais que eu mude os valores dela, por exemplo, vamos ter a categoria, vai ter o ID, o name, description, executive, etc. Então, se eu altero o name e altero o description, é a mesma entidade, como que eu sei que é a mesma entidade? Pelo ID, então não importa se eu alterei os valores dela, e ela é feita realmente para mudar, a identidade é a mesma, porque esse ID é um único, e esse ID é um objeto de valor que depois eu vou explicar, relaxa, mas simplesmente entenda que uma entidade é algo que é um identificador, e ele é um único no seu sistema, esse identificador é único, os valores da entidade podem mudar, mas ela continua sendo a mesma, mais ou menos esse conceito, e por enquanto não pense em banco de dados ainda, embora indiretamente a nossa entidade vai sim se transformar em um banco de dados, ou seja, uma tabela do banco de dados, com os dados do banco de dados, mas pensa a entidade simplesmente como a regra do negócio, e tem bastante esse conceito, trabalhar com entidade não anêmica, tudo isso a gente vai trabalhar neste motocore, e agora eu vou mostrar exatamente qual ponto da arquitetura limpa a gente vai atacar, então tudo o que a gente fez agora, entenda que a gente está exatamente neste ponto, então vamos lá, então neste ponto, a gente está neste ponto central aqui, que é a nossa Zentidade, a gente vai trabalhar no coração da nossa aplicação, no core principal, e quando a gente fala em entidade, também é importante lembrar isso, não tem nada a ver com as entidades do teu módulo, do teu ARM, nada a ver mesmo, aqui não tem nenhuma conexão com banco, é simplesmente a lógica, o coração

**[04:36]** do nosso sistema, que é independente de tudo, e a ideia é justamente, por exemplo, eu pego a minha entidade aqui, e levo para o Zend, e levo para outro framework, ou para o Laravel, ou nem mesmo utilizo um framework, ela tem que funcionar da mesma forma, ou seja, ela independe da tecnologia que eu vou utilizar, não importa, por exemplo, se é web, se é uma UI, se é uma IoT, se eu vou acessar esse meu projeto através de uma API, não importa, tudo isso é decisões que eu vou tomar depois, agora a gente vai atacar a complexidade do negócio, ou seja, vamos trabalhar no coração do negócio, na lógica do negócio, independente de questões mais técnicas, de decisões mais técnicas, então perceba, nesse momento a gente está aqui, tem também toda a questão aqui de comunicação, então perceba que eu não posso daqui comunicar com as camadas externas, mas as camadas externas podem comunicar com as minhas entidades, e também tem as questões de impacto, por exemplo, se eu altero uma entidade aqui, automaticamente ela vai impactar tudo para cá, então perceba que tem esses pontos bem importantes, e obviamente na prática tudo vai fazer muito mais sentido.

**[05:45]** Então é isso aí, se prepara porque vem coisa muito legal a partir de agora. Um grande abraço e até lá.

---

← [Código-fonte](../m02-codigo-fonte/f338-m02-a01-codigo-fonte.md) · [Iniciando o ciclo de TDD entidade de categorias](../m03-entidade-categorias/f338-m03-a02-iniciando-o-ciclo-de-tdd-entidade-de-categorias.md) →
