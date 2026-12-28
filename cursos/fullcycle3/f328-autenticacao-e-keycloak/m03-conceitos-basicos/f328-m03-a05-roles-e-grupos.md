---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Autenticação e Keycloak"
modulo: "Conceitos básicos"
aula: 5
titulo: "Roles e grupos"
duracao: "14:26"
status: transcrita
conteudo_id: 10870
video_id: "c5463035-f185-43ea-a248-b1d3def52397"
temas: []
---

# Roles e grupos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Autenticação e Keycloak](../f328-autenticacao-e-keycloak.md) › [Conceitos básicos](f328-m03-conceitos-basicos.md)

← [Realms](../m03-conceitos-basicos/f328-m03-a04-realms.md) · [Internacionalização e tradução do admin](../m03-conceitos-basicos/f328-m03-a06-internacionalizacao-e-traducao-do-admin.md) →

## Transcrição

**[00:00]** Nós já tivemos uma visão geral das principais coisas do Kikloke, e agora está faltando roles e grupos. Nós já tivemos um entendimento do que as roles fazem aqui no sistema, mas agora vamos focar no conceito e na usabilidade disso dentro do Kikloke. As roles, como o próprio nome em inglês diz, é o papel. Vai ser o papel de usuário, o que o usuário pode ver ou o que ele pode executar dentro da nossa aplicação aqui do Kikloke, ou também isso pode representar o que esse usuário pode ou não fazer nas nossas aplicações, porque as nossas aplicações vão usar as informações de autenticação e autorização que estão no Kikloke. E essas roles definidas aqui dentro do painel administrativo, elas têm uma categoria, vamos dizer assim.

**[00:54]** Eu consigo trabalhar com dois tipos de roles no Kikloke. O primeiro deles é o Realm Roles, que a gente já viu aqui no curso. Nós já vimos lá que, por exemplo, a Realm Role Admin permite que eu tenha qualquer tipo de permissão dentro do sistema. Eu posso ver outros realms, posso criar usuários, clientes, posso fazer qualquer coisa que eu quero, que a gente atribui ali para os usuários que vão ficar associados ao realm que a gente vai considerar que vai administrar os outros realms. Tenha uma role para dar permissão para o usuário poder criar um realm.

**[01:41]** Essa aqui, que eu já falei dela aqui no curso, mas convém agora falar nessa aula, que é a aula específica de roles. Toda vez que eu crio um realm, o Kikloke cria essa role por padrão e essa role tem uma diferença, ela tem uma igualdade em relação ao admin, mas ela tem diferença em relação às outras três. Ela é uma role compositive, que significa que ela vai compor outras roles. Na verdade, ela é uma role que agrega outras roles para que a gente agrupe várias permissões que a gente quer correlacionar e não ficar tendo que clicar em várias, ligar várias permissões com o usuário. Eu só associo aquela ali e estou associando com as outras também.

**[02:28]** Essa role aqui, ela não pode ser excluída, ela é padrão do realm. E ao associar ela com o usuário, toda vez que você cria aqui um usuário no Kikloke, ela é associada por padrão e o usuário vai ter essas permissões aqui. O usuário vai poder verificar o próprio perfil, ele vai poder ver o perfil dele, que é diferente dele poder gerenciar, que é o manage account. Se ele tiver somente esse view account associado diretamente, ele pode acessar as informações do perfil dele e não pode mexer, eu posso querer ter esse tipo de funcionalidade aqui no Kikloke. Mas ao habilitar isso aqui, eu posso ver, eu posso gerenciar e tem essas duas aqui de cima.

**[03:18]** Esse offline access, ele tem a ver com os clients, que a gente vai abordar daqui a pouco. Eu posso permitir que um client do Kikloke consiga interagir com as minhas informações, lembra lá do nosso resource server, ele pode offline, sem que eu esteja ali aberto com a aplicação no meu browser, etc., esse client pode intervir sobre essas informações lá, sobre o que for o alvo, em meu nome. Então, se o usuário tiver isso aqui, ele pode fazer essa permissão, habilitar essa permissão nos clientes.

**[04:06]** Esse uma authorization aqui, na verdade, esse uma é um acrônimo para User Managed Access, significa que eu posso gerenciar as concessões de permissões dos meus clientes. Tenho certeza que você já viu isso alguma vez, trabalhando, se você fez um login, usando a sua rede social em alguma aplicação, e alguma vez você acessou o painel, você viu essa aplicação cliente que está acessando os recursos do Google, do Facebook, etc., em meu nome, ele tem essas e essas permissões. Vai ter um painel que você consegue conceder ou desconceder, inclusive, não, eu quero desabilitar isso aqui, esse cliente é um cliente malicioso, você chega lá e desabilita. Então, com essa opção aqui, você consegue fazer essa própria gerência dessa concessão do acesso ao seu usuário que os clientes têm.

**[05:00]** Então, essa role aqui é uma role padrão, uma role que a gente acaba habilitando para qualquer usuário, para ele ter as mínimas permissões para poder gerenciar a sua própria conta. Além disso, tem elas duas de forma separada, porque eu posso habilitar elas diretamente uma ou outra, as duas já são habilitadas pelo default roles master. Então, nós já temos uma série de roles dentro do Key Cloaking que habilitam a sua possibilidade de ver, de criar, de consultar e etc. Mas eu posso definir as minhas também. Então, se eu quiser chegar aqui e definir uma role, sei lá, admin financeiro.

**[05:51]** Posso dar uma descrição, posso usar aquela tradução com essa anotação aqui, se eu quiser, e depois definir lá o meu arquivo de tradução, mas não é obrigatório, pronto. Então, eu tenho essa role aqui, e eu posso associar ela com os meus usuários. Então, eu posso chegar aqui no meu usuário, em enroll in mapping, ela vai estar presente aqui. E aí, quando esse usuário se autenticar, é gerado um token que a gente vai ver daqui a pouco, e dentro desse token lá, a gente tem essa permissão. Então, esse admin financeiro, ele tem uma visão geral dentro do meu realm. Então, se eu sou um admin financeiro, eu sou admin financeiro em todo mundo que está interligado aqui com o meu Key Cloak.

**[06:39]** Diferente da gente trabalhar com o conceito aqui de client, que eu não quero falar nele agora, mas eu posso chegar dentro de um client, que vai ser esse cara que quer conectar aqui no Key Cloak, que quer acessar as informações usando o seu nome, eu posso criar também, como a gente tem lá aquele... Vou pegar o novo realm. Nós temos aqui o realm management, nós temos as roles desse realm. É como aquele realm admin, que é um compositive, acessando aqui as roles. Ele pega lá todas as roles padrões de gerenciamento do realm e associa, porque a gente associando isso ao usuário, ele tem todas as permissões para poder fazer tudo ali naquele realm, mas ele não é um sysadmin, ele não é um super usuário, que ele teria que ter aquela outra role lá, admin.

**[07:35]** Então, eu poderia chegar dentro de um client, por exemplo, desse client, não nesse aqui, só que eu não quero criar um agora. Então, vamos usar esse aqui mesmo. Então, eu criaria aqui um admin financeiro. Salvar. Tá? Agora o contexto é diferente, porque quando eu vou associar com o meu usuário, eu vou filtrar o cliente, e aí em realm management eu tenho o admin financeiro aqui em cima. Então, eu posso associar com esse usuário aqui. Então, eu tenho essa role somente no contexto daquele client.

**[08:22]** Então, você pode ter vários tipos de aplicações que vão se conectar no Kiklow, que eu posso ter a área de RH, a área de financeiro, a área de um catálogo de produtos. Então, essa permissão aqui serviria somente lá para esse client. Ela não serviria de forma geral para esse client. Ela não serviria de forma geral para esse conjunto de aplicações que estão se conectando. Então, eu crio uma realm enrolling quando eu quero ter uma permissão global para esses clientes. Eu teria essa permissão em todos esses clientes. Isso faz sentido. Se é uma permissão específica ali para uma aplicação, eu vou lá e crio nesse contexto. Tem como a gente trabalhar com uma autorização ainda mais especializada, uma autorização ainda mais especializada, mas eu não vou falar aqui nessa aula.

**[09:16]** Então, também, tanto com a realm enrolling quanto com a client enrolling, eu consigo fazer a composição de outras roles. Eu posso chegar aqui. Foi aqui que eu criei ou foi no outro? Foi, na verdade, no realm master. Eu cheguei aqui no realm enrolling. Eu posso adicionar, inclusive, a gente viu lá com usuários, questão de adicionar atributos personalizados, eu posso adicionar um atributo personalizado também. Chave valor, adiciono aqui. Então, eu tenho esse valor agora e esse valor é usado. Se eu fizer o acesso da API Ration, eu consigo ver aqui também. E aqui eu posso adicionar também e aqui eu consigo ver quais os usuários estão associados com aquela role.

**[10:15]** Vamos pegar aqui a parte... Na verdade, eu criei aqui no outro. Realm Management. Tem as roles. Tenho o Admin Financeiro. Aqui também eu tenho a mesma situação. Posso adicionar uma chave valor aqui. Salvar. Tenho os usuários naquela role aqui e agora vai aparecer. E um detalhe em relação a essa criação, eu não consigo fazer uma associação com as roles padrões que eu já tenho.

**[11:01]** Por exemplo, eu tenho esse Admin Financeiro aqui e eu quero colocar nesse cara que ele tem uma permissão, que eu estou dentro do Realm Management, eu não consigo fazer uma mudança para poder fazer essa associação, mas eu tenho grupos. Então, em grupos, posso criar aqui um novo grupo. E esse novo grupo, ele tem os membros que são os usuários, atributos também que são os atributos personalizados que a gente precisar. E aqui eu posso selecionar um grupo de roles. Então, esse novo grupo aqui, eu posso falar que ele tem esse default, em Clients, o Admin Financeiro do Realm Management.

**[11:50]** Então, pronto. Com essa nova associação, com essa nova associação aqui, inclusive, um grupo pode ficar dentro do outro, pode ter uma hierarquia mais complexa. Eu vou lá no meu usuário e tem como habilitar pelo painel do grupo também, que eu habilito ele. Então, ao habilitar esse grupo nele, ele incorpora todas aquelas roles. Então, é uma forma bem legal de fazer essa organização das permissões de usuários. Só isso aqui já resolve vários problemas de autorização que a gente tem nas nossas aplicações. Vamos dizer que isso aqui é como se fosse uma ACL. A gente tem aquele Action, Control, List.

**[12:38]** A gente já conseguiria fazer um pouco disso aqui. Portanto, o que você precisa definir é qual é o nível de permissão que você tem. A gente já entendeu que tem as padrões, que se é Realm e Role, é para poder gerenciar, dar permissão em alguma coisa no Realm. Se for alguma coisa de Client, aí é Client Role. Mas você tem que definir se essa permissão sua é geral ou se é associada somente ao Client. Mas algo que é interessante é que no caso de um Realm específico, para você poder dar permissões nesse Realm, não é uma Role do Realm. É uma Role de Client que define as permissões de acesso ao Realm.

**[13:25]** Pararam para observar que todo Client novo, ou melhor, todo Realm novo vai ter ali o seu Realm Management. E é ali que a gente consegue definir todas essas permissões. Claro, porque até dentro do próprio Key Cloak, a gente tem essa hierarquia sendo respeitada. Porque para que eu acesse as coisas do meu Realm, eu tenho um Client que organiza isso. E aí as Realm Roles acabam ficando como para coisas mais genéricas dos próprios usuários. Porque se eu tenho que dar permissão ali, se ele quiser conceder o acesso offline, gerenciar a sua própria conta, não teria que ser associado a um Client qualquer.

**[14:14]** Então, aqui são coisas mais genéricas, apesar de a gente ter essa configuração das permissões da Role associada a um Client. Show de bola, pessoal. Então, vamos seguir na nossa saga. É isso aí e até a próxima.

---

← [Realms](../m03-conceitos-basicos/f328-m03-a04-realms.md) · [Internacionalização e tradução do admin](../m03-conceitos-basicos/f328-m03-a06-internacionalizacao-e-traducao-do-admin.md) →
