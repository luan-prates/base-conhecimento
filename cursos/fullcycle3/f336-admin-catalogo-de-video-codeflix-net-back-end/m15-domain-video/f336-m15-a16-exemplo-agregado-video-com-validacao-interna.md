---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domain video"
aula: 16
titulo: "Exemplo agregado video com validação interna"
duracao: "12:43"
status: transcrita
conteudo_id: 9507
video_id: "96cfd9d1-60fa-42cf-b2ab-f0cdbdc9835b"
temas: []
---

# Exemplo agregado video com validação interna

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domain video](f336-m15-domain-video.md)

← [Validação da description](../m15-domain-video/f336-m15-a15-validacao-da-description.md) · [Exemplo de como pegar os erros de validações com validação interna](../m15-domain-video/f336-m15-a17-exemplo-de-como-pegar-os-erros-de-validacoes-com.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nesta aula a gente vai dar para o segmento, por enquanto, dos campos que a gente já tem implementado, se a gente ver aqui o nosso Video Validator, a gente está validando a Description, a gente também está validando o Title e, por enquanto, a gente tem regras apenas sobre esses campos. A gente tem outras regras, tipo, o One é obrigatório, mas o One é um inteiro, então não tem como passar no Null. Também o Opened, o Published é obrigatório, mas também são booleanos, então não tem como passar no Null aqui. Então, até aqui, tudo certinho, o nosso Validator está ok, porém, agora a gente vai fazer de uma maneira um pouco diferente ali, a validação do vídeo. A gente tem duas maneiras de seguir. A gente pode continuar seguindo com o Always-Valid Domain, aonde qualquer alteração que a gente faça, a gente já lança o Exception e, enfim, nem dê chance.

**[00:52]** Ou, muitas vezes usado junto aqui com o Deferred Exception e com Notifications, a gente não lança essa Exception direto pela rede de agregação e deixa algum cliente externo, a classe, verificar o Notification e fazer o que ele quiser fazer e lidar com ele da maneira que ele achar melhor, seja lançando o Exception, seja fazendo alguma tratativa ali. Então, a gente tem essa linha também, inclusive o Valverde não traz essa linha no livro, só que essa linha sai um pouquinho do Always-Valid Domain, porque isso me deu a brecha de ter a entidade em um estado inválido, ter o agregado em um estado inválido por um certo período de tempo, mas isso não é um problema, deixe que isso seja consciente e você faça as tratativas corretas.

**[01:38]** Então, a gente vai fazer duas maneiras aqui nos próximos passos. Primeiro, eu vou mostrar para você como você faria para ter a nossa entidade em raiz de agregação vídeo ela se auto-validando, gerando Exception assim que algo saia do correto ali e também depois a gente vai fazer algo parecido, só que fazendo ela não se auto-validar, fazendo ela jogar para um terceiro, lidar com as Notifications, lidar com Validation, que é como a gente vai subir. Mas primeiro eu vou fazer ali com ela se validando só para mostrar para vocês que são duas opções que dá para a gente fazer. Escrevendo o Default Validation. Então vamos lá, a gente já está com tudo aqui, então o meu vídeo aqui, eu vou fazer um teste que ele tem que me dar uma Exception, porque a gente já fez as validações, então se o Title estiver em branco e se a Description for muito grande, ele tem que me lançar uma Exception com esses erros.

**[02:43]** Então vamos lá, eu vou vir aqui. Vou criar um novo teste. E aqui então, eu vou lá, Instantiate. Na verdade, é, Instantiate, Throw, Throw Exception when Title is not, Throw Exception. Na verdade, eu não vou pôr when Title, porque a gente já validou cada item especificamente lá na Validation, eu vou colocar aqui, Throw Exception when not valid. Apenas isso, ok?

**[03:31]** Quando não estiver válido, lança a Exception, é isso que vai acontecer. Então aqui, o Expected Title, eu vou colocar um título inválido. Na verdade, o título inválido vai ser um título em branco, e a Description inválida vai ser uma Description com Get Too Long Description, ok? Então, ok, e aí eu vou dar aqui o Domain Entity vídeo, criando ele, e aqui, na verdade, esse cara, eu espero que ele me gere uma Exception, ok? Então vou vir aqui, agora, o que eu farei? Eu vou criar a nossa Action, é, var Action igual. E aí a Action vai ser isso aqui, eu vou estar instanciando esse cara.

**[04:19]** Então aqui, Action.Should, Throw, Domain Entity, Domain Exception, na verdade, acho que é Domain Validation, né? Validation Exception, vamos revisar aqui lá no Domain. Aqui a gente tem as Exceptions, e a gente tem Entity Validation Exception. Então eu venho aqui, Throw, Entity Validation Exception. Tem que melhorar o Entity Validation Exception, ok? Pronto, e aí a mensagem a gente pode colocar, é, na verdade, a gente não precisa colocar tudo aqui, né? A mensagem vai ser somente Validation Errors, ok?

**[05:06]** O restante aqui a gente pode tirar. With Message Validation Errors, né? E aqui acho que a gente consegue verificar a Exception. With Inert Exception, With Message. Deixa eu ver se aqui eu consigo pegar a Exception, Throw. Esse Throw vai me retornar, não sei se vai me retornar aqui. Uma Exception Assertion, né? Ok, então. With Message, a mensagem também me retorna uma Exception Assertion. Ok.

**[05:52]** Deixa eu só ver se eu consigo pegar essa Exception aqui. And which var? Porque nessa Exception vai nos retornar dois, vai nos retornar duas mensagens e aí eu queria verificar aqui. Deixa eu ver se isso se mete, se ele realmente vai... Acabou me retornando uma.

**[06:42]** Esse X aqui acaba sendo um Enumerable. Entity Validation Exception. Mas eu não entendi porque ele é um Enumerable, né? É somente um retorno que vai retornar. Mas bom, vamos por enquanto fazer a Validation com a mensagem. Tem que nos retornar com a mensagem Validation Errors, ok? Então, na hora que eu rodar, ele vai ter que me retornar com esse cara. Aí na sequência a gente faz uma maneira que a gente pega a Exception e verifica as mensagens. Mas então esse carinha aqui, se eu rodar, provavelmente ele vai... não vai dar problema nenhum, ele vai falar que não esperava uma Exception, que não aconteceu. Ok, aqui, né?

**[07:32]** Expected, né? Então ele esperava uma Entity Validation Exception, né? To be thrown, but no Exception was thrown. Então uma Exception foi dada. Por quê? Porque eu não estou validando, né? Minha validação está em um caminho externo, né? O new não chega a validar. Então quando eu dou o new aqui, ele não está validando nada. Ele só está preenchendo e mesmo que esteja em estado de inválido, continua assim. Então agora a gente vai fazer uma maneira com que eu jogue o erro de Validation Errors, caso eu dê um new ou dê um update e deixe o meu agregado em um valor inconsistente. Então o próprio agregado já vai saltar esse Exception, eu vou mostrar como fazer isso com Defraud Exception, Defraud Validation, e depois a gente vai fazer como a gente vai fazer mesmo, né? Depois a gente vai refatorar e deixar como a gente vai manter para os próximos capítulos, que é deixar essa validação externa mesmo, mas apenas para mostrar.

**[08:23]** Então eu vou vir aqui no meu vídeo mesmo, né? Porque, bom, está quebrando, então agora bora fazer passar, né? Então vamos lá na nossa entidade Vídeo, aqui no Domain, Entity, Vídeo, ok? E aí aqui no Vídeo, né, a gente tem aqui o CreateDate, belezinha, e aí a gente vai fazer igual a gente já vinha fazendo, né? Eu vou criar aqui um Private, Validate. Na verdade, esse Validate, ele nem vai ser Private, ele pode ser Public. Na verdade, aqui como a gente vai validar internamente, ele vai acabar sendo Private mesmo, né? Mas depois a gente vai refatorar e ele vai ser Public, porque a gente vai deixar para um cliente externo validar e proceder como ele quiser. Então aqui a gente vai fazer void desse cara, e aí conforme a gente vinha fazendo, ao final aqui a gente vem e manda esse cara fazer isso, ok?

**[09:16]** Então aqui, o que eu posso fazer? Eu posso criar aqui então uma Notification, né? var NotificationRender, NotificationRender igual new NotificationValidationRender, ok? E aí eu posso criar também, né? var Validator igual a new VideoValidator. E aí esse VideoValidator vai ter o vídeo, né, que é esse próprio que a gente está, está nele, e o NotificationRender, ok? E aí eu chamo Validator.validate, Validate. Ao final, verifico, né, se o meu NotificationRender tem erro, NotificationRender.hasErrors.

**[10:08]** Então, na verdade aqui, se tem erro, eu venho aqui, throw new, DomainException, na verdade é, ChangeValidationException. E aí eu passo aqui exatamente para a mensagem, né? ValidationErrors, ValidationErrors. Deixa eu ver se era isso mesmo, ValidationErrors, ok. Bom, aqui está reclamando, Type in Notification, ah tá. Eu poderia chamar de NotificationRender com h-, beleza.

**[10:54]** Vamos ver agora se o nosso teste passa. Venho aqui. E agora ele validou realmente, validou certinho, né? Ele teve a validação, a validação dentro da própria agregação, e usando o deferred validation. Ok, a validação aqui, o VideoValidator é um cara externo, o NotificationRender é um cara externo, porém, às vezes a gente fala, sempre que usa new é um acoplamento. Mas se a gente for ver as ideias aqui, o próprio business aqui é acoplado, o Video e o VideoValidator, eles são muito íntimos, não tem como desacoplar, porque no próprio negócio eles são acoplados, então realmente a gente acaba criando toda uma estrutura ali, com validator e etc, para criar uma estrutura genérica, mas o próprio VideoValidator e o Video, eles são acoplados com certeza.

**[11:53]** Ok, então não tem importância a gente fazer isso aqui. E aí, essa é uma maneira de eu fazer o self-validation aí no próprio agregado. Então, ele próprio chama aqui e ele já joga exception. Ah, beleza, mas aí eu queria que esse exception me levasse os erros também. Então, eu posso adicionar aqui nessa EntityValidationException os erros para depois verificar, que é o que a gente vai fazer na próxima aula aqui, só para a gente fechar, como ficaria se o validate fosse interno. Ok, e aí na próxima aula a gente adiciona a lista de erros nessa exception e aí eu mostro para vocês ali como que a gente faria para pegar ali por fora. E aí a gente fecha essa parte da validação, esse exemplo da validação interna e aí a gente faz um refactor para deixar a validação externa para a gente também poder ver essa outra maneira. Beleza?

**[12:38]** Bom, muito obrigado por estar aqui mais uma aula e até a próxima. Abraçamos, valeu hein!

---

← [Validação da description](../m15-domain-video/f336-m15-a15-validacao-da-description.md) · [Exemplo de como pegar os erros de validações com validação interna](../m15-domain-video/f336-m15-a17-exemplo-de-como-pegar-os-erros-de-validacoes-com.md) →
