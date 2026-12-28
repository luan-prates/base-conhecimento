---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Autenticação e Keycloak"
modulo: "Conceitos básicos"
aula: 3
titulo: "Habilitando acesso super user aos usuários"
duracao: "08:39"
status: transcrita
conteudo_id: 10868
video_id: "818e1c63-e337-4906-9384-6adb7752af4d"
temas: []
---

# Habilitando acesso super user aos usuários

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Autenticação e Keycloak](../f328-autenticacao-e-keycloak.md) › [Conceitos básicos](f328-m03-conceitos-basicos.md)

← [Verificação de email e senha temporária](../m03-conceitos-basicos/f328-m03-a02-verificacao-de-email-e-senha-temporaria.md) · [Realms](../m03-conceitos-basicos/f328-m03-a04-realms.md) →

## Transcrição

**[00:00]** Na última aula, nós criamos uma nova conta de usuário. O nosso objetivo aqui é dar a permissão de administrativo naquele Helm Master no Key Cloaking. Então, na definição desse usuário, nós brincamos ali com a verificação da conta, que é enviado um e-mail lá para ele com um link para poder ativar aquela conta ali. Enquanto não for ativado, ele não vai conseguir fazer o login. E também adicionamos um password temporário. A primeira vez que o usuário faz o login, é pedido para ele poder fazer a redefinição do password. Então, agora o nosso status da nossa autenticação aqui é o seguinte. Até voltar para o que a gente fez na aula passada, nós até conseguimos fazer o login, mas sem autorização para ver o Helm Master, que, inclusive, está selecionado aqui.

**[00:48]** E ele carregaria outros Helms, mas eu não tenho nem essa permissão. Apesar de ele ter entrado aqui no Master, se eu tivesse logado em qualquer outro reino, ia mostrar a mesma coisa. Como que eu faço para poder habilitar esse usuário também, para ele ter as mesmas permissões do usuário administrativo? Eu estou logado nessa outra aba aqui do meu navegador com o usuário admin. Então, vamos acessar aqui o usuário admin. E ver as permissões desse usuário. Então, aqui em role mapping, que são os papéis de usuário, nós temos as permissões habilitadas para ele no momento.

**[01:36]** A gente vai falar de roles aqui ainda no curso, em vários momentos, mas é bom que a gente até fale várias vezes, que você vai... Talvez você já até entenda como funciona roles, mas a gente tem aqui um conceito bem diverso. Existe role espalhada para alguns cantos aqui do curso, aqui do Key Cloak. Então, essas roles que estão aqui, elas são associadas diretamente com o usuário. Tem outras formas de a gente associar essas permissões com os usuários também. Então, esse usuário tem duas roles. Tem esse default roles master, que é uma role que é atribuída por padrão a todo usuário que você cadastra no realme. Essa permissão aqui faz com que ele tenha permissão sobre a própria conta e também que ele possa acessar alguma coisa relativo ao realme.

**[02:33]** Mas a gente não vai entrar nesse contexto agora. Não quero falar exatamente dessa role. Mas você já sabe que ela tem que ser atribuída a todo o usuário da nossa aplicação. Na verdade, até... Não necessariamente você precisaria habilitar ela para todo o usuário. Quando você olha aqui, ela está até habilitada. Por questões de convenção do Key Cloak. Mas se a gente não a habilitasse ela, ou fosse um usuário que não tivesse necessidade nenhuma de acessar aqui nada do Key Cloak, nem mesmo a sua própria conta, nem precisaria disso aqui. Mas se você quer dar permissão para ele poder acessar a própria conta dele ali e redefinir os dados, essa role aqui tem que estar atribuída ali.

**[03:25]** Então, a gente considera uma role padrão que fica lá. Mas a questão toda, para ele ser um admin, é essa role admin aqui. Essa role admin... Inclusive, aqui eu posso fazer um sign para poder desligar do próprio usuário. Ela está definida aqui em Realm Roles. Então, nós temos vários níveis de roles com os papéis de usuário. Posso ter uma role para poder criar um realm. Essas duas aqui de baixo servem para a gente poder gerenciar a nossa autenticação. Tem a padrão do próprio realm, se eu criar uma nova, um novo realm XPTO, então, vou ter um default roles XPTO que a gente vai atribuindo aos usuários.

**[04:24]** Esse create realm aqui, claro, ele é elevado também, porque se o usuário tiver esse cara, ele vai conseguir criar um realm, mas o admin que vai ser uma role que vai dar poderes extremos dentro do Key Cloaking. Então, se eu tiver ela, eu posso fazer qualquer coisa. Eu administro o meu realm principal, que pode ser o master, administro os outros realms, posso acessá-los, posso excluir usuários, eu posso fazer o que eu quiser. Eu tenho permissões ilimitadas dentro do Key Cloaking. Uma role também pode ser composta por outras roles, porque eu não queria entrar muito nesse assunto agora, então, eu posso reaproveitar em uma role o sentido de outras roles.

**[05:13]** Então, esse admin é composto pelas permissões básicas do Realm Master. Então, se eu associar ela com o usuário, eu consigo ver tudo. Então, vamos fazer o seguinte aqui. A gente está... Ali, vou para users, vou chegar aqui. Vou habilitar a minha role admin. Agora, eu tenho também o admin. Agora, eu vou atualizar aqui a minha aplicação. E eu já estou com acesso geral. Então, eu posso acessar usuários, posso acessar os clientes, eu tenho totais permissões sobre o meu painel. Então, aqui a gente fecha o cerco, como que seria a habilitação de um novo usuário para a parte administrativa da aplicação.

**[06:07]** Voltando para essa aplicação aqui, olha só o que eu vou fazer. Vou chegar aqui e vou tirar... Na verdade, eu nem precisava dessa mania de a gente clicar no checkbox. Tirei aquele default roles master. Quando eu chego aqui, mudou alguma coisa? Não, eu continuo conseguindo acessar usuários e etc., mas quando eu vou gerenciar a minha conta, olha que loucura. Eu não consigo acessar. Então, aquela role é atribuída por padrão para os usuários poderem gerenciar as suas próprias contas e também que é uma preparação se ele precisar ser esse cara administrativo aqui. Então, vamos voltar para lá, porque senão a gente não vai conseguir fazer nada aqui.

**[06:56]** Eu vou assinalar novamente essa role. Agora a gente vai ver que essa parte aqui vai voltar. Ou pelo menos, acho que vou ter que fazer o login de novo. Provavelmente, né? Então, vamos fazer aqui o login novamente. De bola. Agora eu vou conseguir gerenciar as minhas informações, ver aquelas mesmas informações que a gente já tinha visto na aula passada. Tá? E aqui, eu vou repetir isso várias vezes, porque vão sendo muitas as informações que a gente vai passando aqui durante o curso. Nós temos esse Realm Master como gerenciadores dos outros realms. A gente pode criar um novo realm, que ninguém sabe o nome, que ele é o gerenciador dos outros realms, mas a gente sempre tem que ter esse cara para se precisar de fazer qualquer coisa.

**[07:51]** A gente tem que ter como se fosse um sudo na nossa máquina para poder ter acesso e modificar o que for necessário, recuperar alguma coisa, enfim. A gente tem que ter alguma conta para conseguir gerenciar as outras contas. Isso você vai acabar definindo na hora que você cria aqui o seu realm. Normalmente, as pessoas tendem a usar o Realm Master, deixando ele como o padrão para poder gerenciar os realms, mas posso chegar a qualquer momento aqui e criar um novo para ele ser o cara. Posso criar qualquer um para poder gerenciar os outros. Show de bola. A gente já viu aqui essa parte. Daqui a pouco, também, a gente vai mexer com esses realms. Então, vamos seguindo aqui a nossa saga, pessoal.

**[08:36]** É isso aí e até a próxima.

---

← [Verificação de email e senha temporária](../m03-conceitos-basicos/f328-m03-a02-verificacao-de-email-e-senha-temporaria.md) · [Realms](../m03-conceitos-basicos/f328-m03-a04-realms.md) →
