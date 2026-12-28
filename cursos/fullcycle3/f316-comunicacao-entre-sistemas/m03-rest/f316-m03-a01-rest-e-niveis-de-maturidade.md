---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Comunicação entre sistemas"
modulo: "REST"
aula: 1
titulo: "REST e Níveis de Maturidade"
duracao: "09:00"
status: transcrita
conteudo_id: 6807
video_id: "abac37c2-7396-4e00-9d0e-96e4a164b04e"
temas: []
---

# REST e Níveis de Maturidade

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Comunicação entre sistemas](../f316-comunicacao-entre-sistemas.md) › [REST](f316-m03-rest.md)

← [gRPC](../m02-codigo-fonte/f316-m02-a02-grpc.md) · [Method e Content Negotiation](../m03-rest/f316-m03-a02-method-e-content-negotiation.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente vai falar ali sobre REST. É um assunto que muitos desenvolvedores já conhecem, mas são raros os desenvolvedores que têm uma profundidade maior sobre isso. Muitos desenvolvedores, inclusive, apenas pensam que REST é organizar aqueles recursos, como a gente coloca ali, e também escolher o verbo correto na hora que você vai trabalhar. Mas REST está além disso e é agora que eu quero dar uma boa recapitulada com você, para que você fique craque em relação a isso. Maravilha? Então vamos nessa comigo, porque vai valer a pena. Show de bola? Então vamos lá. REST. O que significa REST, inclusive? Vamos lá. Os muitos desenvolvedores já sabem, entre aspas, trabalhar com REST. REST significa Representational State of Transfer, e ele surgiu em 2000. É muito engraçado, porque a gente pensa que REST faz pouco tempo, que a gente tem um monte de API REST e tudo mais, mas ele veio de uma tese de doutorado, uma dissertação na realidade de doutorado, desse cara Roy Fielding. Eu não sei nem falar o nome do cara direito, mas é o que é. E ele surgiu ali em 2000. A grande sacada do REST é em relação à parte de simplicidade, porque através do próprio HTTP, você consegue estabelecer comunicação, fazer sistemas realizarem transações de uma forma mais

**[01:40]** padronizada. O mais bacana de tudo é que, como você consegue realizar essas transações, o REST sempre vai partir ali do princípio que você está trabalhando de forma stateless, ou seja, sem guardar estado. E é por conta disso que muitas vezes a gente precisa realizar uma transação, a gente precisa estar autenticado, e é por isso que você tem que passar um token o tempo inteiro. Por quê? Porque o servidor não é obrigado a saber que o Wesley é Wesley. Cada requisição é uma requisição totalmente independente, não há sessão que vá saber que é você que está realizando aquela operação. Então REST não trabalha com estado, é totalmente stateless. E uma outra coisa muito interessante em relação ao REST é que muitos recursos de quando a gente está trabalhando com REST, nós temos a possibilidade de fazer com que esses caras aí sejam cacheados. Então essa é uma ideia, um resumão do que a gente está acostumado a ouvir em REST, principalmente quem já é desenvolvedor, provavelmente você já tem ouvido falar. Porém, eu quero falar de um assunto muito importante e é aí que começa a mudar um pouco algumas coisas de figura. Por quê?

**[03:04]** Porque o REST tem níveis de maturidade, então muitas pessoas acabam pensando aí que REST no final das contas é somente trabalhar ali com GET, POST, PUT, DELETE, etc. Mas REST tem níveis de maturidade, esse nível de maturidade é conhecido como Richardson Maturity Model. E o primeiro nível de maturidade basicamente é o nível zero. E esse nível zero basicamente ele parte do princípio que tudo que você acaba trafegando por HTTP, você realiza uma transação. Então eu posso inserir alguma coisa no banco de dados, eu posso realizar procedimentos, procedures. E é por isso inclusive que era muito comum a gente ter algo que a gente chama e utiliza até hoje chamado de RPC, que é Remote Procedure Call.

**[03:58]** Basicamente você está realizando uma transação do lado do servidor, mas essa transação ela não precisa ter padrão algum. Esse é o nível zero, é quando você não tem nenhuma padronização. Porém a gente tem um nível 1 aí de maturidade, e esse nível 1 de maturidade basicamente ele fala o seguinte, você vai começar a utilizar a partir de agora RESOURCES. E o que são os RESOURCES? Os RESOURCES são, vamos dizer, o substantivo daquilo que você está trabalhando. Nesse caso aqui PRODUCT, eu posso ter ali um verbo HTTP que eu vou trabalhar com GET, a minha URI a partir dali vai dizer que eu vou querer pegar o PRODUCT, provavelmente com ID 1. E essa operação vai ser referente a buscar o POST para inserir, o PUT para alterar, o DELETE para remover.

**[05:02]** E perceba que isso aqui é o verbo HTTP sendo utilizado, mas uma padronização clara do que a gente vai trabalhar. Ou seja, nesse caso o nosso RESOURCES de PRODUCT, ele pode ser inserido, alterado, removido e etc, totalmente baseado aí nos verbos HTTP. Porém, o que acontece quando a gente está trabalhando com REST, os verbos HTTP têm representatividade. E quando você coloca realmente essa representatividade e utiliza de verdade, você vai para um nível 2 de maturidade, que é realmente partir do princípio que você está utilizando o verbo certo para a operação correta. Nesse caso eu tenho o GET, que ele vai servir sempre para recuperar uma informação, o POST para inserir, o PUT para alterar, o DELETE para remover.

**[05:55]** Nós temos outros verbos, a gente até vai falar aqui sobre um outro camarada, mas de qualquer forma, você saiba que hoje em dia, se você está trabalhando com REST, trabalhando com os verbos, organizando o padrão das suas URLs, baseado num recurso, no ID e o que você está fazendo, sim, você está trabalhando com REST, até mesmo com nível de maturidade 2. Porém, o que acontece? O REST tem um outro nível de maturidade também, que muitos desenvolvedores acabam desconhecendo, que é o nível de maturidade 3. E que eu vejo que são poucas APIs que conseguem retornar e responder dessa forma. E esse nível 3, ele é chamado de RATEOAS, eu não sei nem como que a gente pode pronunciar isso em português, mas ele tem uma sigla em inglês, ele significa Hypermedia as Engine of Application State. Basicamente, o que esse camarada faz?

**[06:56]** Ele sempre vai responder o seu endpoint, mas também trazendo o que mais você vai poder realizar, a partir daquilo que você acabou de fazer. Por exemplo, aqui vamos imaginar que eu fiz uma consulta aqui, mandei o método GET, fiz uma consulta e aí eu recebi dados da conta. Então eu tenho o número da conta, quanto que eu tenho de saldo na conta e logo embaixo, se você perceber, eu tenho uma lista de links e esses links vão dar pra mim os próximos passos que eu posso fazer com aquele recurso de conta, por exemplo. Então, nesse caso, eu posso realizar um depósito, eu posso fazer um saque, eu posso transferir ou até mesmo eu posso encerrar essa conta. Então perceba que esse nível de maturidade, ele é tão bacana porque a sua API, ela fica auto explicável, ela tem realmente o conceito de hipermedia, que é o que a internet tem. É pra isso que nós temos a internet, uma página, uma mídia, um link ligado com outro link o tempo inteiro.

**[08:05]** Então, quando nós chegamos nesse nível 3, é porque a gente tem uma maturidade muito grande, que nós conseguimos ir além da informação, mas sempre pensando no usuário final, que vai consumir a nossa API para trazer esses tipos de informação. Então, isso aqui é um ponto importantíssimo pra você se ligar. Eu não sei se você já conhecia isso aqui, mas lembre-se, a sua API, ela pode ser mais do que simplesmente listar informações. Ela pode trazer informações que vai ajudar o outro desenvolvedor a tirar mais proveito dela. Então, isso aqui, o nível de maturidade 3, ele faz isso. Beleza? No próximo vídeo, a gente vai continuar e falar de alguns aspectos importantes também sobre REST.

**[08:55]** Vamos lá! Legendas pela comunidade Amara.org

---

← [gRPC](../m02-codigo-fonte/f316-m02-a02-grpc.md) · [Method e Content Negotiation](../m03-rest/f316-m03-a02-method-e-content-negotiation.md) →
