---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "Compose para desenvolvimento"
aula: 6
titulo: "Definição de variáveis de ambiente"
duracao: "11:45"
status: transcrita
conteudo_id: 14690
video_id: "c22edd47-2fb9-4152-88c3-913102589834"
temas: []
---

# Definição de variáveis de ambiente

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [Compose para desenvolvimento](f403-m04-compose-para-desenvolvimento.md)

← [Definição de argumentos](../m04-compose-para-desenvolvimento/f403-m04-a05-definicao-de-argumentos.md) · [Healthcheck e depends_on](../m04-compose-para-desenvolvimento/f403-m04-a07-healthcheck-e-depends-on.md) →

## Transcrição revisada pela plataforma

Continuamos aqui no nosso curso de Docker para Desenvolvimento. Na última aula, a gente falou sobre argumentos, e agora vamos falar sobre variáveis de ambiente. Ficou bem claro que os argumentos ficam só no processo de build da imagem e depois são descartados, enquanto as variáveis de ambiente ficam presentes durante todo o ciclo de vida da imagem e do container.

Ou seja, se eu defino uma variável de ambiente, ela está lá dentro do container. Se você precisa de um valor que tem que ficar dentro do container, já sabe: use variável de ambiente.

Vamos para a nossa aplicação. Temos uma aplicação Node.js que vai se conectar com o MySQL. No index.js, eu já defini as credenciais via variável de ambiente, que é o mais adequado para a gente ter dinamismo na configuração da aplicação.

Mas a questão é: como vou fazer essa definição? Eu poderia, por exemplo, chegar aqui e definir todos aqueles valores – como o **dbhost** (que seria *db*, por causa do nome do service) – e definir os outros valores aqui. Mas a gente está pensando no ambiente de desenvolvimento.

E acontece que, muitas vezes, não são só essas opções. Na hora de configurar o MySQL, eu posso querer trabalhar com debugs e outras coisas. Então, em ambiente de desenvolvimento, posso mudar esses valores por vários motivos: ou porque estou rodando a aplicação e quero ver alguma coisa, ou porque estou fazendo testes automatizados e preciso mudar alguma diretiva do banco para ter mais performance ou algo assim.

Definir esses valores fixos aqui não seria legal, por quê? Esses valores já viriam como variáveis de ambiente direto, e se o desenvolvedor na máquina mudar, o Git já vai começar a reclamar que o arquivo foi modificado. E, não dá para fazer commit disso.

Então, precisamos que isso seja dinâmico. No caso do MySQL, a gente vai ver isso daqui a pouco, mas é a primeira configuração, a princípio, pra subir pelo menos um usuário com o banco de dados; só que a gente quer mais dinamismo.

E mais dinamismo conseguimos com um arquivo de Envy. Eu vou pegar esses valores e definir dentro dele. Posso chamar, em vez de *Environment*, de *Envy File* e passar meu arquivo. E posso passar quantos Envys eu quiser – eles são mesclados. O env que vem depois, por exemplo, se eu tiver um env *dev* com variáveis iguais, o que estiver definido depois prevalece sobre o que vem antes.

Mas pense aqui: eu não vou fazer commit do arquivo de env. Vou colocar ele no *gitignore* pra ficar ignorado. O que normalmente a gente faz é ter um arquivo *env.example*, que eu prefiro usar nas minhas aplicações. Assim, cada desenvolvedor cria o seu na máquina e tem liberdade pra fazer as mudanças que precisar.

Agora, vamos fazer um novo docker-compose up passando o arquivo; subimos tudo – show de bola! E agora, quero entrar no meu container e fazer o npm start. Inclusive, na última aula, quando eu tinha falado sobre os argumentos, acho que não fiz o "-build" para voltar à versão 3.1.7, então vamos forçar isso novamente; depois, vamos entrar lá.

Então, npm start. Pronto. Vamos ver se, primeiro, o servidor está funcionando direitinho. E está aqui.

Deve haver um teste DB. Ele conectou com o DB, então deu certo. Isso permite que cada um defina seus próprios valores locais, oferecendo dinamismo. Entretanto, há outro problema. No ambiente de desenvolvimento, podemos rodar a aplicação ou realizar testes, e às vezes é necessário alterar esses valores. Por exemplo, o banco de dados (o DB) está configurado incorretamente; ele indicou que estava conectado, e, para confirmar, é necessário rodar novamente e, por meio de um print env, verificar o db name, o db password, etc. Com o comando npm start, a comunicação com o banco de dados ocorre corretamente.

Assim, uma vez definidas essas variáveis, elas permanecem disponíveis. Se for necessário alterá-las enquanto a aplicação está em execução — por exemplo, executando npm run test e, em seguida, npm start —, se as variáveis já estiverem definidas no container, elas não serão atualizadas. Para modificar os valores, é preciso reiniciar o docker-compose up. Assim, para o cenário da sua aplicação, esse comportamento pode não ser o mais adequado, pois o env será carregado em tempo de execução, seja pela aplicação ou pelos testes, podendo até ser um env diferente.

Uma alternativa é utilizar o path.env override. Ao passar um env dessa forma, ele se torna obrigatório. Se esse env não for definido ou se for renomeado para XPTO, o Docker Compose emitirá um erro informando que o env deve ser definido. Em determinadas situações, pode ser desejável configurar um env override que não seja obrigatório. Nesse caso, o sistema tentará ler o env; se não existir, não ocorrerá erro, mas as variáveis existentes serão sobrescritas pelas que estiverem definidas. Essa é uma outra opção a ser considerada.

Além disso, é possível aplicar a abordagem apresentada na aula anterior com argumentos, permitindo a passagem de variáveis de ambiente. Por exemplo, pode-se definir uma variável, como XPTO, que será originada de uma variável de ambiente com o mesmo nome ou similar.

Não há indicação explícita de origem, mas, ao inserir essa configuração, sabe-se que o valor provém exatamente daquela variável. É possível usar a sintaxe com dois pontos traço para definir um valor default, o que é permitido. Esse env file seria interessante também na situação do próprio MySQL; se houver um cenário em que o banco de dados seja criado com informações distintas, não se deve inserir os dados de forma fixa, mas sim referenciá-los a partir de um env. Assim, é possível, em determinadas situações, ter um env específico para o banco de dados ou utilizar o próprio env para utilizar essas informações.

Pode-se utilizar um env file para proporcionar mais dinamismo. Embora conheçamos os prós e os contras, na aplicação a definição de save pode ocasionar problemas, pois o valor daquela variável de ambiente é fixado. Ao executar a linguagem de programação, ela terá acesso ao valor já definido da variável de ambiente; normalmente, as bibliotecas dão precedência à variável existente em relação ao valor do arquivo carregado posteriormente.

Portanto, tem prioridade o valor definido como variável de ambiente. Isso pode ser complicado, pois se o banco de dados, por exemplo, tiver o db name definido como "my database", esse valor já estará fixo. Mesmo que o arquivo seja lido posteriormente e a alteração seja feita, o container já terá carregado o valor anterior. Assim, ao executar testes ou reiniciar a aplicação, o db name permanecerá "my database" e não refletirá a nova alteração, pois o valor definido previamente será mantido. Essa é a prática normalmente adotada, mas é importante conhecer as possibilidades, pois, ao mudar de ambiente, pode ser conveniente destruir o container e executá-lo novamente com outros valores.

A escolha da abordagem dependerá do cenário e das necessidades específicas. O fundamental é compreender as alternativas disponíveis, o que contribui significativamente para o desenvolvimento.

## Transcrição

**[00:00]** Olá, beleza? Continuamos aqui no nosso curso de Docker para Desenvolvimento. Na última aula nós falamos sobre argumentos, agora vamos falar sobre variáveis de ambiente. Ficou claro na última aula que argumentos, eles ficam somente no processo de build da imagem e são descartados, e variáveis de ambiente vão estar presentes em todo o ciclo de vida da imagem e container. Então, se eu definir variável de ambiente, ela vai estar presente lá dentro do container. Se você precisa de um valor que tem que ficar dentro do container, já sabe aquela variável de ambiente. Vamos aqui para a nossa aplicação. Nós temos uma aplicação Node.js que vai se conectar com o MySQL. E dentro aqui do index.js, eu já defini as credenciais via variável de ambiente, que seria o mais adequado para se fazer para que a gente tenha dinamismo na configuração dessa aplicação.

**[00:55]** Mas a questão é como eu vou fazer essa definição. Eu poderia muito bem chegar aqui e definir todos aqueles valores, por exemplo, dbhost, que seria db por causa do nome do service, enfim, definir os outros valores aqui. Mas a questão é que nós estamos pensando no ambiente para desenvolvimento. E acaba que às vezes não somente essas opções, mas aqui na hora de configurar o MySQL eu poderia trabalhar com debugs e outras coisas também. Então a gente tem que pensar que em ambiente de desenvolvimento eu posso mudar esses valores por vários motivos. Ou porque eu estou rodando a aplicação ali e querendo ver alguma coisa, ou se não eu estou trabalhando com testes automatizados, aí eu quero mudar alguma diretiva do banco de dados para poder ter mais performance ou algo do tipo.

**[01:50]** Então, definir esses valores aqui não seriam legais, por quê? Esses valores já virariam variáveis de ambiente diretamente, e se o desenvolvedor na máquina fosse mudar, já virariam ali variáveis de ambiente diretamente. E se o desenvolvedor na máquina fosse mudar, olha o que está aqui do lado, né? O Git já está gritando aqui, falando que esse arquivo foi modificado. Eu não posso fazer o commit disso. Então, isso aqui também tem que ser dinâmico. Aqui, para o caso desse MySQL, a gente vai falar daqui daqui a pouco mas é a primeira configuração a princípio pra poder pelo menos subir ali um usuário com o banco de dados mas aqui a gente quer mais dinamismo, mais dinamismo a gente consegue obter com um arquivo de Envy então eu vou pegar esses valores e definir aqui dentro e definir aqui dentro.

**[02:52]** E eu consigo chamar, então, ao invés de Environment, Envy File, e passar aqui o meu Envy. Eu posso passar quantos Envys eu quiser. E eles são mesclados. O env que está definido depois, vamos supor que eu tenha aqui um env dev, se eu tiver variáveis iguais nos dois aqui, o que está depois prevalece sobre o que está antes. Mas vamos pensar aqui nesse caso. Eu não vou fazer commit do ponto env, então eu vou chegar aqui no git ignore, vou colocar que ele está ignorado. O que normalmente a gente faria, no mínimo aqui, é ter um env.example, que eu prefiro fazer nas minhas aplicações.

**[03:37]** Então aqui é o exemplo, e esse cara, cada desenvolvedor vai criar na sua máquina e ele tem liberdade de fazer essas mudanças. Então vamos fazer aqui um novo docker-compose-up passando ali o arquivo então vamos subir aqui show de bola e agora eu quero entrar no meu container e fazer o npm start inclusive na última aula que eu tinha feito os argumentos ali acho que eu não fiz um "-build", para ele voltar a versão da 3.1.7 vamos forçar aqui novamente então agora vamos entrar lá.

**[04:25]** Então NPM Start. Pronto. Então vamos ver aqui se primeiro o servidor está funcionando bonitinho. Está aqui. Então tem que ter um teste DB. Ele conectou com o DB, então deu certo. Maravilha. Então, isso aqui permite que cada um defina os seus próprios valores locais. Isso aqui dá dinamismo, mas aqui ainda assim tem um outro problema. Por quê? No ambiente de desenvolvimento, nós poderíamos rodar a aplicação ou trabalhar com testes, né? E às vezes eu quero mudar esses valores aqui.

**[05:15]** Na verdade, agora, sei lá, o banco de dados, inclusive o DB aqui está errado, né? Inclusive ele mandou que estava conectado aqui. errado né inclusive ele mandou que estava conectado aqui só rodar de novo só para desencargo de consciência o destino e rodar novamente beleza inclusive nessa para poder ver os valores fazer um print env aqui, ele está lá, o db name, vai ter o db password, etc. Então, npm start. Eu estou conseguindo comunicar lá com o banco de dados. Beleza, então vamos voltar para cá.

**[06:01]** Uma vez que eu defino essas variáveis de mente, elas já estando disponíveis, e eu precisar mudar enquanto eu estou manipulando aqui a minha aplicação, por exemplo, eu rodo lá npm run test, aí depois eu rodo npm start, enfim, se eu já definir aqui no container, não adianta nada, esses valores das variáveis de ambiente continuam os que já estão. Se eu precisasse mudar, precisaria ficar rodando novamente o up do docker-compose. Então, talvez para o cenário que você tem da sua aplicação, isso aqui não faça muito sentido, porque você vai definir esse env, e na verdade esse env vai ser carregado ali em tempo de execução ou pela sua aplicação, ou pelo seu teste que você está rodando ali, ele vai puxar também um env, pode ser até um outro env da vida. Então a gente tem que se tocar nesse ponto.

**[07:08]** Vamos, eu vou deixar, na verdade, isso aqui como o que a gente viu. Inclusive, eu quero até passar aqui uma outra alternativa. Eu poderia colocar assim, path.env override. Quando eu passo um env dessa forma aqui, inclusive Ele é obrigatório, tá? Se eu não definir esse env Ou se eu até renomear ele pra XPTO Quando eu for subir com o Docker Compose Ele vai chiar comigo Ele vai falar, opa, você tem que definir o env aí Tá vendo? Mas pode ter alguma situação que isso aqui vai da sua criatividade, do que você necessita fazer.

**[07:56]** Você pode colocar aqui um envi override e falar que ele não é requerido. Isso aqui faz com que esse envi override não é requerido. Isso aqui faz com que esse env override não é obrigatório. Ele vai tentar ler se não existir, está tudo bem. Mas aí esse camaradinha sobrescreve as coisas iguais que estão. Esse aqui é uma outra opção também que eu vou deixar ela aqui. Também a gente consegue fazer aquela situação que eu mostrei na aula anterior com argumentos. Eu consigo passar aqui variáveis de ambiente, por exemplo, eu consigo colocar um XPTO da vida. E posso falar que ele vai vir de uma variável de ambiente chamada XPTO ou até um XPTO etc. Não tem nenhuma ligação de onde está vindo, mas quando eu coloco isso aqui eu sei que está vindo exatamente dessa variável eu posso colocar dois pontos traço para colocar um valor default também isso é permitido, esse env file seria interessante na situação aqui do próprio MySQL também se você tem um cenário que as pessoas poderiam criar ali o banco de dados com informações distintas não coloque as informações dessa forma, puxe também de um env então eu poderia justamente às vezes ter um env aqui para o banco de dados ou às vezes ter o próprio env em si, e usar essas informações aqui.

**[09:32]** Então, vou colocar que eu poderia usar um env file para trazer mais dinamismo aqui também. A gente já sabe dos prós e dos contras, mas aqui no caso de aplicação a definição de save pode trazer problemas porque você acaba colocando sempre o valor daquela variável de ambiente dessa forma aqui. Quando você for rodar sua linguagem de programação ela vai ter acesso ao valor da variável de ambiente, mesmo que se você leia em tempo de execução, normalmente as libs, elas dão precedência para a variável que já está definida, né? E do arquivo que você definiu, vem depois.

**[10:21]** Então, prioritário é o que está definido ali como variável de ambiente já, como valor nat, então isso pode ser complicado, porque você já definiu que o seu banco de dados, esse db name é o seu my database, ele já está como variável de ambiente lá. você está usando dessa forma aqui, acessando o valor da variável de ambiente, mesmo que você tente ler esse arquivo, você mudou aqui para isso aqui, mas anteriormente foi carregado como database, você rodou o seu docker composto dessa forma, mas aí depois que o container está rodando, você fez essa mudança aqui, você rodou o seu teste, ele vai tentar ler mas o db name que está definido é my database e não esse valor aqui esse valor que ele vai ler vai ser descartado isso é o que normalmente é feito mas enfim é importante a gente saber das possibilidades porque as vezes vale a pena ou quando você vai mudar de ambiente é fácil rodar o container para você poder trabalhar, não tem problema nenhum destruir o container, e rodar ele com outros valores também.

**[11:32]** Aí vai da forma que você achar melhor. Mas o que é importante é que a gente entenda o que é possível de fazer aqui, isso que ajuda muito ao desenvolvimento. Então, pessoal, vamos seguir na nossa saga, é isso aí, e até a próxima.

---

← [Definição de argumentos](../m04-compose-para-desenvolvimento/f403-m04-a05-definicao-de-argumentos.md) · [Healthcheck e depends_on](../m04-compose-para-desenvolvimento/f403-m04-a07-healthcheck-e-depends-on.md) →
