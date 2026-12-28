---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Notification Pattern"
aula: 11
titulo: "Criando factory de validação de entidade"
duracao: "07:48"
status: transcrita
conteudo_id: 8366
video_id: "5cc27022-b573-44a3-aed6-29d44fb790f8"
temas: []
---

# Criando factory de validação de entidade

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Notification Pattern](f338-m21-notification-pattern.md)

← [Definindo padrões de validação de forma desacoplada](../m21-notification-pattern/f338-m21-a10-definindo-padroes-de-validacao-de-forma.md) · [Validações avançadas no domínio de vídeo](../m21-notification-pattern/f338-m21-a12-validacoes-avancadas-no-dominio-de-video.md) →

## Transcrição

**[00:00]** Continuando, o que que a gente vai fazer agora? Nós já temos aqui a nossa pré-implementação para fazer as nossas validações. Por ora, eu vou dar um delete, que isso aparenta que nós estamos. Estamos aqui. Beleza. Então, como que eu utilizo esse cara daqui? Porque eu não posso pegar esse nosso VisualArgo Validation e jogar ele diretamente lá no nosso entidade de vídeo. Não faz sentido nenhum, porque eu estaria colocando essa implementação lá no nosso, ou seja, eu estaria colocando essa implementação aqui diretamente lá no nosso entidade. Estaria super, super errado. Então, o que que a gente tem que fazer? Nós já temos a nossa interface, que ele estende, a gente implementa essa interface. E agora eu preciso, de alguma forma, conseguir utilizar esse cara sem indicar exatamente qual que é a implementação. E o que que a gente vai fazer aqui? Nós vamos trabalhar com outro padrão, que é justamente uma Vector. Vector, basicamente, é o que você vai manipular uma entidade, alguma coisa do tipo. Então, você consegue criar uma Vector, que é justamente uma Vector, que é justamente uma fábrica, e ele tem vários processos presente. Imagina uma fábrica mesmo, tem um processo de montagem de feira, montagem de não sei o que lá.

**[01:00]** Então, são vários processos que você pode montar dentro dessa Vector para fazer isso. Então, na prática, como que vai ser? Então, aqui dentro de Domain, eu vou criar uma Vector. Essa Vector é a que vai simplesmente fazer esse bind, essa nossa validação. Vou criar uma Vector, e aqui vamos ter uma Vector de vídeo. Então, vídeo. Você coloca Vector, porque já está dentro do namespace Vector. Vídeo. Validator. Vou colocar Vector. Não resisti. Então, vou definir essa Vector aqui. Então, perceba, eu posso passar para uma Vector, por exemplo, a Vector pode criar, para mim, uma entidade do nosso vídeo, que é uma entidade bem complexa. Então, eu passaria para a Vector tudo que eu precisa para criar essa entidade, e ela criaria para mim. Então, veja, é uma fábrica, um processo, vários processos que eu posso ter dentro dela. Namespace. Namespace é core. Domain.

**[01:57]** Vector. Temos nosso class, que é a nossa Vídeo. Validator. Vector. Bastante atenção nesse que usamos aqui, para não ter erro. Aqui dentro eu vou criar um MapStatic, pode ser qualquer nome. Public. Static. Function. Crate. E aqui entra a mágica agora. Eu vou falar assim, que esse nosso Crate vai retornar algo que implementa a interface, então eu vou obrigar que eu retornar aqui. Está implementando essa interface, então veja que eu estou amarrando Qual que é a interface de validação que a gente criou? Que é justamente essa Validator Interface. Então eu vou falar que vai retornar algo que implementa a nossa Validator Interface.

**[02:49]** Muita atenção para importar isso. Importar do lugar certo. Validator Interface. Perfeito. E aqui sim, a gente faz o acoplamento. Aqui sim eu posso, dentro da nossa Vector, onde fica os acoplamentos. Então aqui eu faço o new, então eu vou retornar, veja que ele não retorna. New. Aí eu preciso retornar uma implementação que utiliza essa nossa abstração. Quem que está utilizando ela? Justamente a nossa Vídeo. Largal. Validator. E nesse cara aqui, eu preciso passar para ele, justamente, não para ele, mas para o método validate, a entidade. Beleza, então a gente tem a Vector, que cria esse cara para mim e está tudo certo. Esse foi um dia que eu falei, não, eu não quero mais utilizar as validações do Largal. Eu quero utilizar agora as validações XPTO. Eu venho aqui nessa Vector e mudo isso. Simples. E basta simplesmente eu criar uma nova validação e implementa essa interface. Só isso e nada mais. Veja que a gente está totalmente desacoplado seguindo essa metodologia aqui. Isso que faz total diferença. Então a ideia é justamente deixar nosso domínio bem, ou seja, bem abstraído de quem está realmente utilizando. Ou seja, não faz a mínima ideia de quem está utilizando essa classe aqui. Ele simplesmente sabe que está validando, tem o NotificationButton e etc. Não faz nada mais. Então agora eu vou lá no nosso Vídeo. Vem aqui no nosso Vídeo. Vou lá nas nossas validações. Hoje a gente fez as validações dessa forma aqui, só para exemplo didático mesmo. Eu vou remover tudo isso. Aqui agora eu passo nossa Vector, que é a nossa VídeoValidatorVector. Lá a

**[04:29]** gente criou um método estático. Eu criei um método estático para não ter que fazer um nil aqui dentro. E esse Create, veja que ele já retorna para mim a instância do nosso VídeoValidator interface. Perfeito. Então como ele retorna isso, eu já consigo ter acesso ao método Validate dele. Então eu já consigo ter acesso a isso. Então eu passo para o nosso Validate. E aqui no Validate, o que ele espera? Deixa eu falar uma coisa aí. Porque o Validate, ele espera a própria entidade. Ou seja, a class que implementa este end da entidade. Qual class este end da entidade? A própria Vídeo. Então eu faço um Girth. Só isso e nada mais. Então com isso eu estou passando essa própria entidade aqui e já está nela dentro do meu VídeoValidator interface. Ou seja, dentro desse cara aqui. Então logo eu tenho a interface aqui. Só para debugar, vou dar um DD na própria entidade para a gente ver o que nós temos de valores aqui. Perfeito. Perfeito. Tudo certo. E vamos ver se realmente está funcionando. Eu vou lá no nosso VideoUnitTest. Só para ver o nosso debug. Vou dar um Ctrl Alt R aqui. Olha está dando erro aqui. Por que? Por que?

**[05:38]** VideoLarvelValidatorNotFound. VideoLarvelValidator. Foi errado. Vou dar um Ctrl Z aqui. VideoLarvelValidator. Perfeito. Sem erro. Só para ver se o código que está usado. Vou dar o teste aqui de novo. Deixa eu ver se o namespace ficou errado. Deixa eu ver se o namespace. CoreDomainValidation.

**[06:23]** VideoLarvelValidator. CoreDomainValidation. VideoLarvelValidator. Eu nomeei o nome da classe. Ok. Agora eu tenho o nome do arquivo também. CoreDomainValidation. VideoLarvelValidator. Para de dar erro. Já parou. Volta aqui no nosso teste. Volta de novo. E veja que imprimiu justamente a nossa entidade. Pronto. Agora eu tenho a entidade. A partir do momento que eu tenho a entidade com todos os dados dela, ou seja, eu tenho toda a entidade aqui. Eu tenho a configuration. Eu tenho o Opened. Eu tenho a Description. Eu tenho o Title.

**[07:11]** Se eu simplesmente converter isso para Array, se fossem atributos públicos, eu simplesmente podia fazer um Cache de Array ali nessa entidade. Ou seja, isso daqui. Já fez isso aqui. Um Cache. Eu já consegui dar acesso aos atributos públicos. No caso não são públicos, não tem que ser mesmo, porque estão montando revalidações. E a partir desse momento agora a gente consegue fazer tudo com esse efeito. Ou seja, já tenho a entidade aqui e eu posso utilizar o Larvel, ou qualquer outra solução que eu quiser, para validar como bem entender. Então é isso aí. Vamos agora fazer essa validação real.

---

← [Definindo padrões de validação de forma desacoplada](../m21-notification-pattern/f338-m21-a10-definindo-padroes-de-validacao-de-forma.md) · [Validações avançadas no domínio de vídeo](../m21-notification-pattern/f338-m21-a12-validacoes-avancadas-no-dominio-de-video.md) →
