---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Notification Pattern"
aula: 6
titulo: "Utilizando notification pattern na entidade de vídeos"
duracao: "06:43"
status: transcrita
conteudo_id: 8361
video_id: "88137ca0-0072-4c22-b8c0-1d5ccc71f43b"
temas: []
---

# Utilizando notification pattern na entidade de vídeos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Notification Pattern](f338-m21-notification-pattern.md)

← [TDD e notification pattern recuperar erros por contexto](../m21-notification-pattern/f338-m21-a05-tdd-e-notification-pattern-recuperar-erros-por.md) · [Criando entidade abstrata](../m21-notification-pattern/f338-m21-a07-criando-entidade-abstrata.md) →

## Transcrição

**[00:00]** Ok, a nossa class NotificationPattern, ou seja, o nosso NotificationPattern está prontinho, está testadinho, está tudo certinho, e agora o que a gente vai fazer? Vamos realmente utilizar eles aqui para ver como vai funcionar a nossa dinâmica, onde a gente vai empilhar os erros, depois verificar se tem erros, se realmente há erros, a gente informa com todos os erros, isso de única vez. Então eu vou vir aqui no nosso Validation de vídeo, que é o que eu vou aplicar, obviamente esse mesmo exemplo aqui você pode aplicar para a categoria, para a gênera, é bem interessante você fazer isso, mudar as validações como a gente fez, utilizando o Domain Validation, e utilizando também o NotificationPattern, que é o que a gente vai fazer agora. Então aqui eu vou remover isso, vou remover todas as validações que eu fiz aqui, e o que a gente pode fazer? Eu vou usar um if, se o título for vazio, empty, nem tem como deixar empty porque na própria validação ela já deixou o título como obrigatório, mas eu vou deixar aqui.

**[00:56]** Quando a gente utiliza o Domain Validation, basicamente o que ele faria é um throw new Int ValidationExcept, estouraria esse except aqui, beleza, é o que a gente está fazendo, mas aí entra aquele problema, ou seja, para cada fieldzinho que a gente tem aqui, ou seja, para cada propriedade, cada atributo do nosso vídeo, ele vai estourar um except em times diferentes. Agora com o NotificationPattern a gente vai acumular todos esses erros e estourar de única vez, isso fica mais interessante, ou seja, fica mais usual para o usuário. Para quem for utilizar, por exemplo, a API e etc. Então, estou verificando se esse valor está vazio, se estiver vazio, o que a gente vai fazer? Eu vou empilhar no nosso Notification esse erro, para depois estourar tudo de uma vez. Vou vir aqui na válvula reável, Notification, Except New Notification, bastante atenção para importar do namespace correto, e não se preocupe que depois a gente vai deixar esse melhor, para não ter que ficar fazendo esse New Notification aqui dentro.

**[01:56]** Isso vai criar uma dinâmica bem mais interessante. Então, se o título estiver vazio, eu vou pegar o nosso Notification, lá está o método de erro, e eu vou adicionar um erro. Aqui é que a gente precisa passar um Array, com as informações do Array, no Array eu passo primeiramente o Contexto, qual é o Contexto que a gente está trabalhando aqui? Vídeo, categoria, gender, e aqui eu passo a Message. Ou seja, eu posso até pegar exatamente como a gente fazia no nosso Domain Validation. Pega aqui o nosso Domain Validation, e passo aqui a mensagem.

**[02:42]** E aqui a mensagem, beleza? Próximo eu posso fazer mais verificações, ou seja, mais validações. Então, o que eu tenho mais aqui? Descubra, o próprio Title mesmo, qual é a quantidade de caracteres? Vou pegar um aqui, strlen, Title, por menor do que 3. Eu vou adicionar um erro, vou falar aqui, Invalid Quantidade. Bem simples, só para a gente testar mesmo. Eu posso usar também para o nosso Description.

**[03:39]** Verificar se a quantidade de caracteres é menor do que 3. Vou empilhar aqui no nosso Notification, Add Error, e beleza. Também, ele está no mesmo contexto de vídeo. Perfeito. Beleza, adicionei todos os nossos erros no nosso Notification. Agora, o que eu tenho que fazer? Eu tenho que verificar se existe um erro, e se existe um erro, eu estou no único exception. Só isso, e nada mais. Então, eu posso vir aqui, fazer um throw. Não me arrebatava o throw, eu tenho que verificar se existem erros. Como a gente verifica se existem erros? Eu faço um Add Error, retorna pro false. Então, se retorna pro false, eu faço um if. Então, se existem erros, eu faço um throw.

**[04:26]** Aí, eu até posso utilizar aquele Entity Validation Exception. Ou, eu posso criar uma excepção específica para o nosso Notification Pattern. Por enquanto, eu vou instalar o nosso próprio Entity Validation Exception. E a mensagem, qual que é a mensagem? Lembra que a gente já fez a mensagem lá? Aqui na mensagem, eu faço o nosso Notification. Message. E aqui, eu vou pegar a mensagem apenas no nosso contexto de vídeo. Beleza. Está feito. Então, eu vou instalar o nosso Exception. E para testar, eu vou lá no nosso Vídeo Unit Test. A gente tem aqui o nosso teste, que faz as validações de exceção. E ele espera que quando eu passo uma quantidade inválida de caracteres aqui, ele instala a Exception, justamente a nossa Entity Validation Exception.

**[05:16]** Está perfeito. É exatamente o que a gente precisa. E vamos ver se realmente vai continuar funcionando. Vou rodar esse teste aqui de novo. E continuou funcionando. Por que continuou funcionando? Justamente porque a gente fez a nossa implementação aqui, onde eu estourei a Exception. Nesse caso, eu estourei a nossa própria Entity Validation Exception. E assim, uma adenta, uma curiosidade, por enquanto, eu fiz essas validações aqui bem manuais mesmo, mas a ideia foi justamente mostrar como que esse padrão, o nosso Notification Pattern, funciona na prática. Obviamente, depois eu vou mostrar conceitos mais avançados, que a gente vai ter ali padrões, recursos mais complexos, justamente para validar e ter mensagens, obviamente, mais descritivas desses erros aqui. Mas o importante é que você entenda.

**[06:03]** O que a gente fez? Então, agora, ao invés de cuspir erro por erro, na tela, para o usuário, ao invés de cuspir, ah, primeiro o título está inválido, depois a descrição, depois isso, depois aquilo, não, agora a gente faz, empilha todos os erros e mostra de única vez. E caso tenha erros, a gente mostra tudo de uma vez só. Isso daqui torna o processo de usabilidade da nossa entidade, do nosso domínio, muito mais profissional. E a gente segue o mesmo princípio. O nosso domínio, sempre que criar um novo objeto dele, ou seja, nossa entidade, ela sempre vai estar auto-validada. Isso é bem importante. Então, nunca vai ter uma entidade porca, ou seja, uma entidade que não passou pelos critérios e bora para a nossa próxima aula.

---

← [TDD e notification pattern recuperar erros por contexto](../m21-notification-pattern/f338-m21-a05-tdd-e-notification-pattern-recuperar-erros-por.md) · [Criando entidade abstrata](../m21-notification-pattern/f338-m21-a07-criando-entidade-abstrata.md) →
