---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Autenticação e Keycloak"
modulo: "Conceitos básicos"
aula: 4
titulo: "Realms"
duracao: "13:15"
status: transcrita
conteudo_id: 10869
video_id: "d837cb41-ef60-40d2-a8db-d04457a20c6c"
temas: []
---

# Realms

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Autenticação e Keycloak](../f328-autenticacao-e-keycloak.md) › [Conceitos básicos](f328-m03-conceitos-basicos.md)

← [Habilitando acesso super user aos usuários](../m03-conceitos-basicos/f328-m03-a03-habilitando-acesso-super-user-aos-usuarios.md) · [Roles e grupos](../m03-conceitos-basicos/f328-m03-a05-roles-e-grupos.md) →

## Transcrição

**[00:00]** Agora nós vamos falar sobre esse assunto inicial. Você tá começando com Key Cloak, bate na sua cara que esse Realm Master, ainda mais agora com essas últimas versões, fica escrito aqui na cara. Então vamos falar sobre o que é esse Realm. Realm é o que o próprio nome diz em inglês, que é um reino. Então a ideia do Key Cloak é habilitar um suporte multi-tenancy. A definição desse Realm nada mais é do que isso, porque eu posso ter esse servidor de identidade servindo a autenticação de várias empresas, de filiais da minha empresa, posso organizar da maneira que eu quero.

**[00:45]** Então a ideia de você ter vários reinos, o que não é obrigatório, é pra poder fazer essa segmentação por empresa ou por tenant que você tenha, ou inquilino que vai alugar aí a sua aplicação. Porque aí você consegue separar as configurações, os usuários, as roles e etc. Você consegue fazer toda a separação. Então o Key Cloak já vem pronto pra gente poder trabalhar com essa ideia. Vamos criar aqui um novo Realm. Vamos adicionar aqui... Eu não quero fazer upload, você pode colocar uma imagenzinha da sua empresa aqui, eu não quero fazer nada disso. Vou colocar um novo Realm, acho que já está bom.

**[01:30]** Eu posso habilitar ele ou não. Está aqui criado o meu novo Realm. Então eu consigo fazer aqui a mudança. Toda vez que eu faço a mudança aqui, eu vejo o painel focado ali naquele meu Realm. Então quando eu seleciono esse cara, venho aqui em usuários, eu não tenho nenhum usuário associado. Eu chego em master, seleciono os usuários, eu tenho aqui os meus usuários. É bem rápido a interface do Key Cloak. Então nesse meu Realm aqui, eu tenho todas as configurações que eu tenho no meu master. Ao acessar aqui em Configure Realm Settings, lembra lá do painel que a gente configurou email e outras coisas? Então aqui é a configuração do Realm.

**[02:15]** Eu posso configurar o ID dele, que é a identificação dentro aqui do próprio painel do Key Cloak, como que é o nome dele que vai aparecer. O Key Cloak tem várias páginas lá que são abertas para o login e vai aparecer esse nome lá. Posso adicionar HTML e outras coisas também. Inclusive aqui eu já tenho duas definições do meu servidor de identidade que a gente não vai se importar no momento. Aí configuração do login, se a gente vai habilitar uma página de registro, esqueci minha senha, lembre-me para você poder ficar logado. Tem várias configurações. Aquela questão lá do e-mail também. Então lembrando que eu não tenho uma configuração de e-mail mestre para todos os Realms. Cada Realm tem a sua configuração. Então se você for usar o mesmo envio de e-mail para todo mundo, você tem que replicar nesses Realms aqui.

**[03:04]** Tem os temas também, que é a forma que a gente usa para poder estilizar o Realm. A gente vai ver isso aqui no curso. E várias outras coisas aqui. Tem até localização que a gente vai ver depois também, que é possível traduzir essa parte. A questão do token-se. Aqui a gente gerencia os tokens JWT de autenticação, eventos e tudo mais. Então tem a minha nova configuração aqui do Realm. Vamos criar um novo usuário aqui. Vou gerar um novo usuário. Talvez eu usarei o mesmo usuário. User arroba novo Realm. Vou colocar novo Realm assim, ponto com. Aí vou duplicar aqui.

**[03:49]** Lembrando que o que é obrigatório é apenas o user, nem estou colocando o e-mail. Apenas por conveniência. Ele está verificado que eu não quero mais habilitar essa questão. Aqui vem o Zezinho do Realm. Pronto. Está aqui o meu usuário. E agora vou definir uma senha para ele também, para a gente poder ver como funciona essa questão aqui do login. Não é senha temporária. Pronto. Definido aqui o meu password. Ao acessar clientes, nós vamos ter algo parecido com o master. Então, eu tenho o meu Security Admin Console, que é a minha parte do Realm. Não é para acessar o master, porque está vendo aqui na URL que mudou para novo Realm.

**[04:36]** Então, esse endereço aqui para eu poder acessar esse painel aqui. Então, ao criar aquele usuário, lembra que eu falei lá da role padrão? Nós temos uma role padrão, que é o default roles, mais o nome do Realm. Essa role aqui, ela é criada toda vez que um Realm acessa. Essa role aqui, ela é criada toda vez que um Realm novo é criado. E você não consegue excluir essa role. Ela é obrigatória aqui. Tem algumas roles que você não consegue excluir. Inclusive, ele está falando aqui que não pode ser removido. E ela serve ali como padrão. Ficou de bola. Então, vamos pegar aqui a parte privada para a gente tentar fazer um login novamente.

**[05:27]** Vou pegar aqui o endereço desse novo Realm. Copiar. Aí aqui a gente vai colocar o endereço. Está vendo? Novo Realm. Eu poderia ter mudado esse nome lá na hora de fazer o cadastro. Lá naquela parte do configure do Realm Settings, aqui vai ser novo-realm.com, mais a minha senha. Ficou de bola. E aqui a gente vai ter o mesmo erro que teve lá com o master, porque com aquela role padrão, eu só vou conseguir gerenciar a minha própria autenticação. Então, tenho acesso aqui às minhas informações, posso mudar e etc.

**[06:12]** Ah, mas e se eu quisesse ser um gerenciador desse Realm? O que eu teria que fazer para ter essa permissão? Então, voltando aqui, nós estamos, olha só, como admin, para poder fazer toda essa gerência. Nós vamos acessar o nosso usuário. E aqui em Role Mappings, nós podemos fazer a ligação com algumas roles. E agora vamos observar um pouco mais atentos esse painel, porque a gente pode ter centenas, milhares de roles aqui e aparecer tudo de uma vez só ficaria muito inviável. Então, esse painel acaba omitindo um pouco as buscas.

**[06:58]** Aqui ele está mostrando somente as realms da role. Olha, eu só tenho essas duas aqui. Inclusive, eu gosto de deixar marcado pelo menos uns 100 por página, ou 50, para às vezes não achar que está faltando role nesse caso. E aqui eu posso colocar Filter by Clients. E aqui nós vamos ter várias roles que são associadas àqueles clients que estão aqui. Nesse caso aqui, aplicações do próprio Key Cloak que são consumidoras do próprio Key Cloak.

**[07:45]** Então, são essas aplicações que eu como usuário que agora nesse realm que ele não vai ter permissão limitada, que eu vou associar uma role para eu ter a permissão de acesso. Então, vamos lá novamente. Está vendo aqui embaixo que a gente tem um realm management e ele é também um client que trabalha em conjunto com aquele Security Admin Console. Então, se a gente colocar aqui um Manager Realm, a gente vai conseguir gerenciar esse realm que eu associei. Isso aqui não aparecia dessa forma antes. Na verdade, em versões anteriores do Key Cloak ele tinha um campo select, multilinha e tal, que não era difícil de mexer, mas não ficava tão claro quanto estava agora.

**[08:39]** As informações estão bem mais claras. Agora, voltando lá para a nossa base de bola, aqui já mudou que eu tenho acesso agora e eu já consigo ver esse reino aqui. Mas para que eu tenha as outras permissões aqui, acho que eu peguei a errada. A gente tem aqui um gerenciamento de usuário. Aqui, eu peguei a errada, não é o Manager. Posso até tirar ela. Tem a admin do realm.

**[09:31]** Cadê ela? Eu vi ela aqui. Aqui, é essa aqui. Vamos salvar ali. Agora, ao atualizar, a gente vai ver a mágica acontecer agora que tudo apareceu. Então, consigo ver os usuários, consigo ver os clientes. E é interessante de nós vermos aqui essa role que, na verdade, não é aqui. Como é uma role do client, olha só. A gente tem esses dois clientes aqui que trabalham para que a gente tenha acesso a esse console administrativo para poder gerenciar o próprio realm. Nesse cara aqui, nós temos as roles dele também.

**[10:21]** Então, vai ter aqui a nossa role admin que a gente vai ver que ela é compositive. Então, ela compõe outras roles. É como se ela fosse um grupo de roles. Aqui, nós temos as roles associadas. Tem ali todos os realms e managements. Eu posso ver clientes, realm, ver usuários, gerenciar usuários e outras questões, outras miudezas também. Essa separação que a gente tem entre um client, realm e management e security console, por que tem essa separação? Voltando para cá. Inclusive, aqui no Security Admin Console, nós podemos ver em role, não tem nenhuma role associada. Esse client, ele foi configurado para que a gente consiga ter um consumidor que vai acessar a área administrativa.

**[11:16]** Então, imagine que esse cara aqui, na verdade, ele é a aplicação React. Ele é a aplicação React que vai consumir as informações administrativas do Key Cloak. Então, ele é só esse cliente que vai usar a autenticação do Key Cloak. Mas nós temos nesse outro cara, realm e management, como o cara que vai configurar o client que especifica as permissões que os usuários têm que ter para consumir, lidar com as informações do realm. Então, esses dois trabalham em conjunto. Esse cara aqui não vai ser uma aplicação que nós vamos acessar diretamente.

**[12:04]** Mas ele é um cliente que tem essas configurações que vão acabar sendo utilizadas por esse outro. Então, por isso que um é administrativo no sentido lógico e o outro é só a configuração da parte do cliente. Então, nós temos essas permissões aqui. Vimos também que essas roles não são tão simples assim como se imaginava. A gente já sabe agora criar um realm admin, um compositivo desses outros caras. Então, basicamente, isso aqui resume o que tem dentro do Key Cloak. Nós temos eventos, autorização, clientes, o próprio realm, grupos que têm a ver com as roles, os clientes e aqui são outras miudezas, questões aí da autenticação em si.

**[13:00]** É basicamente isso. O Key Cloak, é claro, isso aqui é só a pontinha do iceberg. Dentro disso aqui, nós temos todos os protocolos e tudo que o Key Cloak consegue fazer para a gente. Show de bola, pessoal. Então, vamos seguir na nossa saga. É isso aí e até a próxima.

---

← [Habilitando acesso super user aos usuários](../m03-conceitos-basicos/f328-m03-a03-habilitando-acesso-super-user-aos-usuarios.md) · [Roles e grupos](../m03-conceitos-basicos/f328-m03-a05-roles-e-grupos.md) →
