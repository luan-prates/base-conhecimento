---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "Implementação dos modelos de autorização"
aula: 3
titulo: "Padrões utilizados para verificar a autorização"
duracao: "15:38"
status: transcrita
conteudo_id: 15788
video_id: "f9f92f24-1d31-42bf-a87c-41041266b11b"
temas: []
---

# Padrões utilizados para verificar a autorização

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [Implementação dos modelos de autorização](f428-m08-implementacao-dos-modelos-de-autorizacao.md)

← [Principio do minimo privilegio](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a02-principio-do-minimo-privilegio.md) · [Autorização orientado a permissões](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a04-autorizacao-orientado-a-permissoes.md) →

## Transcrição

**[00:00]** Vamos falar agora sobre padrões de autorização, ou seja, padrões que vão nos ajudar a aplicar essa autorização, verificando se o usuário tem permissão para poder executar tal tarefa ou não. O que eu vou falar aqui serve para qualquer linguagem de programação ou frameworks, desses frameworks mais modernos. Apesar da gente ver depois ali com o ExpressJS, esse conceito serve para a sua linguagem preferida. Então, pensando em aplicar essa verificação, se o usuário tem permissão para poder executar tais coisas, a primeira estrutura que nos vem à cabeça, como a gente usou na última aula, são ifs. A gente vai usando ifs espalhados em todos os lugares.

**[00:46]** Vai se espalhando ifs se tem determinada role ou não. A gente ainda está aqui na... Não começamos nem a implementar ainda diretamente o writeback, mas seria isso. A questão não é criminalizar o if, ele pode ser necessário em determinadas situações. Você está verificando alguma questão mais específica, aí você vai usar um if lá num determinado momento do código. Agora, se a gente só usa ifs para poder fazer essa verificação, então nós estamos correndo um sério risco de tornar a nossa aplicação muito difícil de refatorar e se manter ao longo do tempo. E com certeza a gente vai ter uma aplicação com um tempo de vida longo. Ela tem que ter essa manutenção, ela tem que estar apta à mudança.

**[01:34]** Isso não pode ser um parto, uma dor. Quando eu utilizo o IFES, eu vou diluindo isso, vai se espalhando, vai se tornando cada vez mais difícil de entender o que está acontecendo, vai entrando em conflito com as regras de negócio. Então, nós temos que combinar esses IFs, pelo menos, com outras estruturas para tornar o nosso código mais sustentável. O primeiro padrão que nós vamos ver aqui são os middles, que nós já vimos como que se funciona com o próprio Express então quando o usuário faz a chamada aqui para o sistema eu vou ter uma estrutura que vai preceder a execução da minha rota que é o middler e aí você tem várias formas de fazer essa verificação eu posso ter um middler registrado aqui pré essa rota, que ele tem acesso às roles que são permitidas, ou talvez até eu tenha aqui um mapeamento global, rota midor, e aí tem algo global que ele acaba consultando para poder depois fazer o acesso aqui.

**[03:06]** Então, eu não teria mais esses ifs aqui a princípio. Então, essa verificação a princípio, se eu sou um administrador, se eu sou um professor ou qualquer outro papel, ficando no middle, a gente deixa de usar uma série de ifs, mas onde que eu usaria um if? Às vezes eu tenho que verificar, ele é um professor, mas eu tenho que verificar determinado atributo, entraria depois lá no Aback que a gente vai ver depois. Mas o ponto é que eu vou eliminando esses ifs aqui. Mas decorator também é um padrão interessante para poder usar nisso. Decorator é um padrão que existe nessas linguagens mais novas. ele pode agir diretamente ali na rota isso depende muito de como a linguagem está fazendo essa implementação ou ele pode agir também em conjunto com os midrots, mas o que a gente tem que entender a princípio é que midrots é um design pattern tá, então decorator é um design pattern. Tá? Então, decorator é um padrão de design muito importante.

**[04:31]** E ele tem dois objetivos. Obviamente decorar, mas aqui eu prefiro falar documentar algo ou alterar a influência de algo. E nós podemos trabalhar com, isso depende do framework que você está fazendo, nós podemos trabalhar das duas formas aqui. Vamos imaginar então, quando eu estou acessando a minha rota, aqui. Vamos imaginar então, quando eu estou acessando a minha rota, eu poderia ter aqui em cima, normalmente esse decorator tem uma sintaxe assim na maioria das linguagens, eu coloco aqui, por exemplo, roles, tem que ser admin e professor. Então esse decorator aqui, talvez o nome dele não estaria legal, mas ele por si só já tem o código para evitar acessar a rota e ele já consegue retornar um erro caso a role do usuário autenticado não contenha essas roles específicas, talvez o nome requiresAuth seria melhor aqui nesse caso para mostrar que o middleware tem uma ação, então ele está alterando a influência da rota em si, no caso da função que vai ser executada.

**[05:59]** Mas eu poderia colocar aqui um roles com admin e teacher também, isso aqui é um outro modelo que é utilizado. Nesse segundo aqui eu estou documentando. Então, o que vai acontecer aqui? Eu vou ter um middle. E esse middle, ele sabe qual rota que vai ser executada logo em seguida se der tudo certo. Então, ele consegue pegar o contexto da execução e ele consegue extrair as informações necessárias.

**[07:06]** Esse é o ponto. Antes aqui ele extrai, ah, eu preciso de admin e de teacher. Então aqui acontece a verificação e ele já despacha o erro. Isso vai depender muito de como o framework trabalha. Eu fiz a implementação aqui no Express, para a gente poder ver como que se funciona. Na verdade, eu até coloquei esse nome de arquivo aqui, decorator, não tem só decorator aqui, eu vou colocar authorization patterns, vai ser melhor.

**[07:54]** Então aqui está um midor, um exemplo de um midor que faz a verificação, esse aqui seria um exemplo para poder trabalhar com a estrutura nativa do próprio express. Nós vamos passar quais são as roles que tem que ter para poder acessar aquele recurso. Então, esse middle ele vai retornar a função que recebe a request response next aí dessa listinha aqui eu verifico se o usuário tem alguma delas, se ele não tem nenhuma delas eu retorno o erro então ficaria exatamente dessa forma aqui eu retorno o erro.

**[08:47]** Então ficaria exatamente dessa forma aqui. O Express permite que na hora de fazer a configuração da rota, eu coloque um midder que vai preceder exatamente essa execução. Mas eu tenho aquele midder lá que faz a autenticação, que ele executa lá atrás. Então esse aqui é um middleware específico dessa execução que poderia ser reusado aqui nas outras também. Eu passei aqui a minha listinha, ele já faz a validação para mim. Acho que eu tô rodando aqui o meu projeto, deixa eu ver.

**[09:41]** que eu acho que é o usuário que está relacionado aqui com o curso Então a gente pode pegar aqui o teacher1, que eu acho que é o usuário, que está relacionado aqui com o curso. vou colocar teacher1 ah, eu consigo criar agora se eu for um usuário que é estudante então aqui vou colocar como student1 e ele vai negar. Então, por caso do express que trabalha, tem muitos frameworks na comunidade Node que são assim, trabalham com essas funções, um middle seria mais adequado. Mas como que seria a implementação de um decorator?

**[10:29]** Isso aqui seria um decorator. Decorator sempre, em qualquer linguagem, vai ser uma função que aí você tem acesso ao contexto do que está sendo executado. Porque você pode estar em uma função XPTO e aí você coloca o decorator em cima dela. Então, esse decorator tem acesso aos metadados do que está sendo executado. Seja uma função, o decorator também pode ser usado em uma classe, ou pode ser usado em uma variável qualquer, como ainda em um método.

**[11:22]** No caso do JavaScript, nós não conseguimos utilizar o decorator numa função. A função não está dentro de uma classe. Tem a diferença entre função e método. Já em outras linguagens, é possível. Você tem que verificar a linguagem. Então, não daria para usar, aqui no caso do Express, nem se eu quisesse separar essa funçãozinha aqui não ia dar certo, tá? Mas eu consigo se eu quiser mudar o estilo do Express criando uma espécie de um controller, dá pra poder fazer. Mas eu tenho que alterar a estrutura dele, programar algumas coisas que não é complicado, mas normalmente se trabalha dessa forma aqui, se a aplicação for um pouco maior, aí tem aplicações que o implementam dessa forma, mas enfim.

**[12:15]** O decorator, essas informações aqui, é justamente o contexto, aí eu receberia aqui as informações da classe, da variável ou do método específico. Mas eu consigo pegar aqui nesse caso qual é o método original que vai ser executado, e aí esse descriptor.value que é a função, eu estou criando uma função que vai ser executada antes da minha função original que eu gravei aqui em cima, porque eu estou alterando a função que vai ser executada de fato. Então, se eu colocar esse decorator, no caso, aqui, eu estou alterando como o método vai ser executado, a influência que a gente tinha falado lá.

**[13:07]** Então, ela verificou se está tudo ok, aí aqui faz esse apply passando as três informações para que ela seja executada. Então, no caso desse decorator aqui, nós estamos fazendo com que o decorator já haja fazendo essa verificação. Mas o que você vai normalmente encontrar em frameworks não é esse modelo. O decorator vai apenas registrar as roles específicas. Aí, num midder da forma que a linguagem trabalha, imaginando que você tenha... isso aqui eu vou até deixar comentado para quem não tem influência depois, mas a gente vai ter lá o midr xpto.

**[14:02]** Em determinadas linguagens, com frameworks, esse middle pode ser uma classe também, não tem problema nenhum, mas você vai ter um serviço, alguma estrutura do contexto da execução, então desse contexto eu consigo extrair as informações dos decorators. Então, desse contexto, eu quero pegar aqui as roles. Então, eu teria aqui as roles envolvidas. Aí a questão vai ser comparar as roles do contexto de execução com as do usuário.

**[14:56]** Aqui o uso, enfim, do usuário autenticado. Tá? Mas imagina dessa forma, como que fica mais interessante porque eu não preciso mais desse if aqui fica no middle, fica muito melhor o reuso disso mas pode, como eu falei em determinadas situações que a gente tenha que fazer uma outra isso aqui seria uma pré-verificação, poderia ter uma verificação mais específica, mas fica muito mais fácil de fazer a manutenção disso. Então fique de olho nesse caso e evite fazer esses ifs aqui dificultando a manutenção do seu código.

---

← [Principio do minimo privilegio](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a02-principio-do-minimo-privilegio.md) · [Autorização orientado a permissões](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a04-autorizacao-orientado-a-permissoes.md) →
