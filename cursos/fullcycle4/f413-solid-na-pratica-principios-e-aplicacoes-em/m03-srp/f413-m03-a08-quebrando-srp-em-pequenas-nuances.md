---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "SOLID na prática - Princípios e aplicações em design de software"
modulo: "SRP"
aula: 8
titulo: "Quebrando SRP em pequenas nuances"
duracao: "07:31"
status: transcrita
conteudo_id: 15419
video_id: "51dbe421-9131-41eb-848d-65ead23e9e5c"
temas: []
---

# Quebrando SRP em pequenas nuances

[Full Cycle 4.0](../../00-full-cycle-4.md) › [SOLID na prática - Princípios e aplicações em design de software](../f413-solid-na-pratica-principios-e-aplicacoes-em.md) › [SRP](f413-m03-srp.md)

← [File Upload Service](../m03-srp/f413-m03-a07-file-upload-service.md) · [Report generator](../m03-srp/f413-m03-a09-report-generator.md) →

## Transcrição

**[00:00]** Bom pessoal, agora a gente entra num outro tipo de patamar de violações do SRP. E esses caras aqui, eles acabam sendo detalhes muito sutis e que a gente só percebe quando o nosso programa começa a virar uma bola de neve. Eu não estou falando de preciosismo aqui, mas eu quero que você entenda de uma forma bem clara esses pontos de razões de diferentes motivos de mudança. Olha só que interessante. Em tese, esse código aqui, ele está legal. Então, eu tenho um DTO, se você não sabe o que é um DTO, ele é um Data Transfer Object, ou seja, é um objeto que ele só serve pra você preenchê-lo e jogar esse objeto de uma parte pra outra das camadas do seu sistema onde eles não tem absolutamente nenhuma regra de negócio, vamos imaginar que eu caí numa API, essa API precisa chamar um service, como que a API vai chamar o service diretamente?

**[01:02]** a gente preenche os dados que vieram da API num DTO, que é uma classe super simples onde você preenche os dados e esse DTO acaba sendo enviado para o nosso service por exemplo que vai executar uma determinada operação então nesse nosso caso aqui ó a gente tem um usuário um user DTO que tem o ID o o nome, e-mail, o password e o created at. Beleza? E aqui a gente tem um serviço de cadastro de usuário. Ou seja, eu tenho um register user que recebe o meu DTO aqui. Maravilha. Se o cara não tiver um password, a senha é obrigatória, senão o usuário vai ser registrado. Até então, tudo beleza, eu consigo registrar o nosso usuário.

**[01:48]** Aí, olha só que interessante, eu tenho um User Query Service, ou seja, eu pego o usuário pelo ID e retorno os dados dele para o meu DTO. Por que eu quero fazer isso? Porque eu vou poder, por exemplo usar essas informações para retornar os dados na minha API como assim? vamos imaginar que eu recebi uma chamada de API para eu registrar um novo usuário ou seja, eu recebi um post beleza? então fui lá e registrei o meu usuário com o post passando o DTO para ele agora vamos imaginar que eu vou fazer um GET uma consulta de usuário também na API. Então, o que eu faço? Eu pego o meu DTO, faço uma busca aqui para mim e repreencho o DTO da forma como a gente deveria repreencher. E aí, nesse caso, eu retornei os dados. Então, como é que funciona?

**[02:42]** Para eu registrar o cara, eu crio o meu registration service, registro o usuário com os dados do DTO e para eu buscar o usuário, eu busco pelo ID e retorno os dados do usuário aqui para mim. Qual é o problema aqui nesse caso? Onde que eu estou quebrando o meu SRP no final das contas? Eu estou quebrando a minha responsabilidade aqui não pela forma de como eu busco e não pela forma de como eu registro. Mas a minha quebra aqui está no DTO. Por quê? Porque o mesmo DTO que eu estou usando para registrar está sendo o mesmo DTO que eu estou usando para consultar. Ou seja, quando eu começo a mudar a minha necessidade de registro, ou seja, eu tenho uma razão de mudança de registrar um usuário com uma razão de mudança diferente para buscar um usuário e eu estou usando o mesmo componente, significa que esse meu user.jow, ele tem razões diferentes para mudar.

**[03:50]** E se ele tem motivos diferentes para mudar, ele quebra o single responsibility. E aqui está muito claro, perceba, que para eu registrar o usuário, eu não uso o ID, eu uso o nome, e-mail e password. Para eu buscar o meu usuário, eu tenho que retorn uso o nome, e-mail e password. Para eu buscar o meu usuário, eu tenho que retornar o id, tenho o nome, o e-mail, o created at, que eu não estou usando aqui inicialmente, no DTO, mas eu não tenho o password, porque eu não tenho que retornar esse meu password. Então, se você perceber, eu tenho uma interface, nesse caso, que poderia ser uma classe, a forma como você queira trabalhar que ela tem que se adaptar ou ter campos que ela não vai ser utilizadas em determinados contextos, porque ela está sendo utilizadas em dois lugares diferentes se todos esses campos fossem obrigatórios essa classe ela não poderia ser usada aqui ou ela não poderia ser utilizada aqui, porque ela tem motivos diferentes de existir.

**[04:52]** Ou seja, nós precisamos ter DTOs diferentes. Então, se a gente olhar aqui, olha só como é que eu tenho. Aqui eu tenho UserRegistrationDTO, onde eu tenho nome, e-mail e password. Aqui eu tenho o UserResponseDTO, que eu tenho o id, o name, a string, o createdAt e o status, por exemplo. Beleza? Então nesse caso, eu recebo o DTO de registro e eu retorno o DTO de response somente com os dados que eu preciso. Agora, se pra eu registrar um usuário eu preciso passar a data de nascimento, eu coloco ela no DTO, que vai receber os dados, e utilizo a data de nascimento no meu Registration Service. Mas isso não vai mudar de forma alguma o meu serviço de fazer a busca do usuário. Porque eu não tenho necessidade, pelo menos nesse momento, de trazer a data de nascimento sim ou não. São outros componentes que vão dizer pra mim se eu preciso da data de nascimento. A grande questão é que agora eu tenho responsabilidades claras. Qual que é o grande problema de nós desenvolvedores?

**[05:57]** A gente tentar reaproveitar componentes como isso. E quando isso começa a acontecer, parece algo tão inocente, mas de repente você está tendo outros campos aqui que não são nem mais de user registration, não são nem de service. Ah, mas é DTO, tudo bem. Então, duplique. Mesmo que eventualmente você vai ter uma classe igual a outra. Mesmo que eu tenha um user registration D TO que tenha os mesmos dados que o User Query de TO. Mesmo que eles retornem a mesma coisa. Esse tipo de duplicação, ela não é uma duplicação errada. Por quê? Porque ela muda essas classes, apesar de terem os mesmos campos, elas têm razões diferentes para mudar, elas atendem componentes diferentes, então se elas atendem componentes diferentes, elas são diferentes na sua essência, tá? Então tome cuidado com esses tipos de detalhe, porque essas pegadinhas é um sinal muito claro de múltipla responsabilidade e às vezes a gente fica buscando a múltipla responsabilidade aqui, mas na realidade quem tem múltipla responsabilidade nesse caso é essa minha interface.

**[07:15]** Ela não deveria ser apenas uma, ela nesse caso definitivamente teria que ser duas, porque a necessidade de mudança dela é muito diferente para quem registra e pra quem vai fazer uma consulta. Então fique sempre ligado em relação a isso.

---

← [File Upload Service](../m03-srp/f413-m03-a07-file-upload-service.md) · [Report generator](../m03-srp/f413-m03-a09-report-generator.md) →
