---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Aplicação de Usuário"
aula: 1
titulo: "Comecando o capítulo de aplicação de usuário"
duracao: "08:41"
status: transcrita
conteudo_id: 13474
video_id: "13ae485a-dcad-4f38-80c9-f4111b09905e"
temas: []
---

# Comecando o capítulo de aplicação de usuário

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Aplicação de Usuário](f340-m12-camada-de-aplicacao-de-usuario.md)

← [Testar o agregado de subscription transaction](../m11-finalizando-as-entidades/f340-m11-a22-testar-o-agregado-de-subscription-transaction.md) · [Corrigindo os nomes dos casos de uso de usuário](../m12-camada-de-aplicacao-de-usuario/f340-m12-a02-corrigindo-os-nomes-dos-casos-de-uso-de-usuario.md) →

## Transcrição

**[00:00]** Continuando, agora o que nós vamos fazer? A gente vai dar um início ao importante módulo que é justamente o nosso módulo de usuário. Por enquanto, muitas coisas aqui são repetidas, então o que que a gente vai fazer para ganhar tempo, produtividade, etc? Eu vou copiar o conteúdo de plano, porque ali a gente vai ter um CRUD de usuários, todos os módulos ali são um pouco diferentes, mas o de usuário em si ele é um CRUD, porém o usuário ele tem eventos de domínio que eu vou mostrar com bastante cautela aqui e depois a gente vai fazer o nosso CRUD. Então por ora, a gente vai fazer algo que as vezes complica um pouco, que é ficar copiando e colando arquivos, isso gera alguns bugs, que depois a gente pega isso no teste, mas vai ser mais produtivo dessa forma.

**[00:45]** Então vamos lá. Então eu vou começar aqui, estou dentro de source, nós já temos o nosso módulo de plano, eu vou copiar aqui essa pastinha application inteirinha, copio aqui o nosso plano aqui e aqui e colo dentro de user, beleza, coloco no lugar certo, agora sim. Então aqui dentro de application vai ter o gjoes, eu vou renomear um aqui, tenho que renomear os arquivos e também as classes, podem ser createPlan, ah, mas antes disso tem um ponto que eu estou esquecendo, que é justamente criar esse cara aqui, interface, a gente não criou a interface do domínio, que vai dizer como vai lidar com o nosso domínio.

**[01:32]** Então vem aqui dentro de core, user, domain, aqui dentro de domain nós vamos ter nossas repositories e aqui dentro a gente vai ter o nosso user repository interface. Para adiantar aqui, o que eu posso fazer? Eu pego lá do nosso plan repository interface, coloco ctrl c, colo aqui, atualizo para onde tiver plano, lembrando que está marcado com a diferença de maiúsculos para minúsculos. Se tiver plano eu coloco user, pronto, vamos aumentar o zoom para a gente ver melhor, ok, se eu coloquei o nome do módulo como user, é isso mesmo, user, está tudo ok, aqui para inserir usuário, retorno usuário, aqui para recuperar usuário através do id, point all, lembrando que se você quiser criar um gjoe para esses valores aqui, para não ficar passando valores, pode criar um gjoe, é validaço, o update user e o delete user, então o grande ponto aqui vai ser, quando a gente for inserir um user, eu vou disparar um evento de domínio, por enquanto não vou me preocupar com isso, vou deixar esse evento de domínio para depois.

**[02:56]** Nossa interface está criada e a gente pode dar continuidade aqui, nosso domain está feito, deixa eu só fazer um commit dele, utilizar o seu mod commit, create, user, post start interface, feito, vamos continuar aqui agora, a gente vai para o application e vamos um a um, começa aqui o nosso create plan, vai ser create plan, vai ser create user, esse user, user case, vou colocar som aqui para melhorar, renomeio, depois eu renomeio os arquivos, vamos focar em renomeio os arquivos, depois a gente renomeia o resultado, delete user, get plans, e o get user, acabei renomeiando com eles não, não adiantou, get user, feito, vou renomear os arquivos, não tem importante isso, vou clicar no editor e renomei eles também, get plan, eu coloco user, se você já quiser pular essa aula aqui, porque agora

**[04:42]** basicamente é fazer esse trabalho braçal, lembrando que este módulo aqui, vale lembrar, ele em especial, ele é um módulo, por enquanto, bem arcaico, no sentido de recrute, depois os outros são recursos mais interessantes, só tem que tentar aqui, onde tiver plano, colocar user, onde tiver plano, colocar user. pronto, renomei os arquivos, e agora vou renomear dentro, onde tiver um ctrl F aqui, ou um comand C, vou dar um replace, caso o ctrl H, para quem está no windows e no linux, onde tiver plano, muito cuidado aqui, para marcar as opções, eu coloco user, feito, próximo,

**[06:23]** feito, próximo, feito, pronto, todos os gtools feitos, agora a gente vem aqui para fazer a mesma coisa, vou deixar aberto, já está dando um erro, valida isso, certo, então o que tem nesse primeiro, aqui é na criação do user, depois a gente refatora, se eventualmente meu user tivesse muitas propriedades, eu podia combinar alguns patterns aqui, poderia criar uma vector, algo no domenio de webdesign que é chamada de vector, mas eu podia utilizar uma vector baseada no design pattern builder, faria certo, então aqui por enquanto como estou construindo esse objeto, não estou updating, por enquanto não vou me preocupar com isso não, vou dar um replace também agora, os meus use cases, vou dar um replace,

**[08:04]** onde tiver plano, vou colocar user, este, este, este, este, fiz aí, pronto, nisso não tem nenhuma palavra errada mais, aí depois o que a gente vai fazer é corrigir esses erros aqui nesses use cases, mas por ora já está encaminhado, então é isso aí e bora continuar.

---

← [Testar o agregado de subscription transaction](../m11-finalizando-as-entidades/f340-m11-a22-testar-o-agregado-de-subscription-transaction.md) · [Corrigindo os nomes dos casos de uso de usuário](../m12-camada-de-aplicacao-de-usuario/f340-m12-a02-corrigindo-os-nomes-dos-casos-de-uso-de-usuario.md) →
