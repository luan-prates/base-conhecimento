---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "JWT no backend"
aula: 5
titulo: "Expiração do token JWT"
duracao: "07:57"
status: transcrita
conteudo_id: 15658
video_id: "177fe37a-9363-4d5a-9661-8032e2b013a1"
temas: []
---

# Expiração do token JWT

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [JWT no backend](f428-m04-jwt-no-backend.md)

← [Separação do login e melhorias no tratamento de erros](../m04-jwt-no-backend/f428-m04-a04-separacao-do-login-e-melhorias-no-tratamento-de.md) · [Renovação de tokens JWT](../m04-jwt-no-backend/f428-m04-a06-renovacao-de-tokens-jwt.md) →

## Transcrição

**[00:00]** Vamos falar agora sobre expiração do token. Até o momento, esses tokens que foram criados, eles são forever, eles não expiram. Então, eles podem ser usados de forma indefinida. Isso está correto? Sim. Nós podemos ter situações em que o token pode ser usado de forma indefinida. Se você tem uma aplicação back-end, cliente, dentro da sua empresa, num ambiente seguro, que está se comunicando aqui com essa outra aplicação, então esse token está sendo muito bem guardado. Você não precisa ficar fazendo a geração de tokens cada vez que seja necessário acessar a API REST. Então nós podemos ter esse cenário tranquilamente.

**[00:47]** Inclusive, até mesmo, a gente consegue encontrar esses cenários com determinados serviços. Você vai pegar qualquer serviço do Google para você não ter que ficar fazendo as coisas em nome do usuário que toda hora tem que ficar logando. Você está fazendo tarefas em background em nome dele, tem vários serviços do Google que permitem isso você pode gerar um token de longa duração, ele pode ter aquele Climax com um tempo bem longo ou pode nem existir, então não tem problema esse cenário, mas quando eu tenho uma API que é pública ou que clientes que vão se comunicar com ela são clientes que estão expostos na web, aí não tem jeito. Eu tenho que determinar um tempo de expiração.

**[01:34]** Então, eu tenho que ter aqui o meu Climb padrão do Expiration Time. E aí a questão é qual é o tempo correto para expiração desse token? Um minuto, cinco minutos, dez minutos? Não existe uma resposta correta para isso. É você que vai ter que entender o seu contexto para poder fazer essa definição. Mas existe uma boa prática que um token de acesso JWT é recomendado que tenha-se um tempo muito curto. dado que tenha-se um tempo muito curto. Exatamente para que um token não dure muito tempo, que se acontecer algum ataque e ele for capturado, o atacante não consiga mais usar aquele token ali, ele está expirado, se ele tentar fazer acesso à API, vai dar aquele erro de invalid access token que nós já fizemos ali.

**[02:24]** Então, a questão é essa. Vamos aqui para a nossa aplicação e vamos definir então essa parte de expiração. Então na hora que eu for gerar aqui o meu token, eu tenho um terceiro parâmetro que me permite passar várias coisas. Olha só. É o mesmo algoritmo. Então, aqui eu tenho o expires in. Cada biblioteca vai ter uma forma de trabalhar. Aqui é legal que eu posso colocar assim. Ele vai expirar em um segundo, que eu não farei muito sentido, mas um minuto, dez minutos, dez horas, posso usar esse tipo de notação aqui. Então, vamos colocar que ele vai durar 1 minuto, certo?

**[03:15]** Vamos rodar aqui o projeto. E agora, ao gerar esse token, a gente vai ver que ele é um pouquinho maior do que antes, porque cada vez que eu adiciono uma informação no payload, ele vai crescendo. Então agora eu tenho o meu XP, que é exatamente um timestamp. Está vendo aqui, ele está expirando exatamente nessa hora aqui. Eu não coloquei nenhum timezone ali também no node, mas ele está mostrando ali o horário. Então, considerando que ele vai expirar exatamente aqui nesse horário, eu vou pegar esse token e a gente já consegue perceber que ele não vai valer, ele não pode valer, porque já passou um minuto.

**[04:10]** Na verdade quase, eu estou olhando no relógio aqui. Se eu fizer a chamada, eu até consegui criar, ele ainda não expirou, mas daqui a alguns segundos ele não vai valer mais. Eu posso testar essa outra chamadinha aqui. Por enquanto ele já está inválido. Se eu gerar um novo token, vamos ver se eu consigo fazer aqui o get. Então, venho aqui e faço o get. Ficou pequenininho, mas eu consegui fazer o acesso. Então exatamente na hora de fazer aqui o verify que agora está na camada de serviços, esse verify ele verifica várias coisas. Então ele está verificando a chave secreta e está verificando também a expiração do token.

**[05:07]** E aí até para poder ficar melhor, eu posso pegar esse valor e colocar aqui em uma variável, jwt expires 1. Aí se eu quiser colocar esse 1 minuto aqui, eu posso colocar dessa forma. Então aqui fica processAim mais esse valor. TypeScript vai chiar porque ele define, na verdade, não isso aqui como string, mas ele tem esse string value aqui. Então a gente joga o famoso n para poder resolver o problema. Uma string aqui já é o valor que é necessário. Então vamos lá. Vamos ver se a gente consegue gerar aqui novamente.

**[05:54]** Vamos certificar que está tudo ok. Ótimo. Ele está gerando corretamente. Então, qual seria o tempo de expiração bom para o token? O menor possível. Vamos supor que eu estou gerando esse token, que ele pode ter uma duração de 5 minutos ou de 10 minutos. E aí, por que eu falo de contexto? Porque dependendo dos seus clientes, vamos supor que você tem clientes com uma latência bem alta, ou cenários desse tipo, você pode deixar um tempo um pouco maior para que eles não tenham que fazer uma operação de renovação de token que nós vamos ver daqui a pouco. E aí, isso provavelmente é a dúvida que está na sua cabeça, porque quando o token expirar, eu teria que fazer o login de novo para poder gerar um novo token de acesso JWT.

**[06:42]** Mas aí eu posso fazer a operação de renovar, que nós vamos ter um novo token de acesso JWT. Mas aí eu posso fazer a operação de renovar que nós vamos ter um novo token, mas aquele tempo definido ali que seja 5 minutos ou 10 minutos. Mas normalmente, tempos mais baixos vão fazer com que o seu token fique mais seguro justamente para que se ele vazar. A gente vai conversar disso mais à frente falando sobre ataques e formas de você evitar que o token vaze ou como você se protege melhor disso, porque isso acontece e aí acaba expondo o sistema. Uma vez que você tem o seu token exposto a um atacante e ele ainda está válido, ele pode fazer operações em nome do cliente. E nós podemos ter outras camadas, vamos supor que seja alguma coisa bancária, por isso que sistemas bancários acabam pedindo, às vezes, biometria ou sua senha adicional ali, porque ele não confia exatamente que é você que está fazendo a operação de transferência de dinheiro.

**[07:46]** Enfim, então pronto. Já temos aqui então mais o primeiro Clime, apesar que teve o Wished At, mas é o primeiro Clime que nós trabalhamos aqui.

---

← [Separação do login e melhorias no tratamento de erros](../m04-jwt-no-backend/f428-m04-a04-separacao-do-login-e-melhorias-no-tratamento-de.md) · [Renovação de tokens JWT](../m04-jwt-no-backend/f428-m04-a06-renovacao-de-tokens-jwt.md) →
