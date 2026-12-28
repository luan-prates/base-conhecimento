---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Autenticação e Keycloak"
modulo: "Conceitos básicos"
aula: 7
titulo: "Clients"
duracao: "08:23"
status: transcrita
conteudo_id: 10872
video_id: "d8568be7-6500-4641-99cc-fc0512168fec"
temas: []
---

# Clients

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Autenticação e Keycloak](../f328-autenticacao-e-keycloak.md) › [Conceitos básicos](f328-m03-conceitos-basicos.md)

← [Internacionalização e tradução do admin](../m03-conceitos-basicos/f328-m03-a06-internacionalizacao-e-traducao-do-admin.md) · [A importância do JWT no Open ID Connect](../m04-id-e-access-token/f328-m04-a01-a-importancia-do-jwt-no-open-id-connect.md) →

## Transcrição

**[00:00]** Para a gente poder fechar a visão geral sobre o que cloaking restou o bendito do client, que nós já vimos lá naquele contexto do Altru. Então, ele existe aqui porque por debaixo dos panos nós estamos trabalhando com o Altru. Então, eu tenho que ter o cliente, que é a aplicação que vai acessar os recursos lá do resource server em seu nome. Às vezes, ela não precisa necessariamente de um usuário. Ela mesma é o próprio usuário. Ela se comporta tanto como o cliente como o próprio usuário. Mas, em muitas oportunidades, eu não vou nem falar na maioria, ela vai acessar em nome de usuário.

**[00:47]** Então, sempre para que uma aplicação consiga usar os recursos de identidade do que cloaking, nós precisamos ter um cliente. Não tem uma aplicação qualquer como que eu vou autorizar esse cara a se comunicar comigo, pelo menos, ele tem que ser um cliente. Então, esse cliente tem que ser criado aqui nesse painel e aí nós temos que entender fluxos de autenticação, qual é a forma que esse cliente vai se autenticar no que cloaking. Existem vários desses fluxos importados lá do Altru. Não quero... Não vou configurar isso nessa aula, porque não dá para mostrar todos os fluxos e a gente vai ter que programar um pouquinho para ver como que a coisa funciona.

**[01:34]** Mas a gente pode pegar aqui o caso dessas três aplicações aqui. Essas três aplicações, na verdade, esses três clientes, eles têm uma home associada. Então, significa que são aplicações visuais que vão permitir ali que o usuário interaja e vai ter alguma coisa relacionada com o que cloaking. O Security Admin Console existe em todo o realme. Então, essa aplicação é a própria aplicação que a gente está usando, que ela está acessando os recursos internos do que cloaking, usando um outro cliente que não tem nenhuma aplicação visual, que define ali as regras do realme.

**[02:23]** E essas duas aqui definem a parte da conta do usuário. Essa parte, se eu acessar ela aqui, é o gerenciamento da minha própria conta. Aqui é uma outra aplicação também. A gente pode até ver que o endereço dela, internamente, eu não lembro se ela está dentro do mesmo Project React, mas eu acredito que sim. Mas no contexto que a gente fosse desenhar aqui a arquitetura dessa comunicação, essa aplicação aqui é diferente dessa. Inclusive, acho que eu estou desautenticado, não é? Ou não estou? Aqui eu não consegui entrar. Por que ele está... Ah, na verdade, eu entrei no errado aqui, não é?

**[03:09]** Deixa eu entrar no master. E aqui... Eu vi que eu estava... Se o cloaking estava certo, eu estava errado, porque eu estava tentando entrar aqui no acount, no acount relacionado ao realme, novo realme, e minha conta está associada a esse outro realme. Então, essa aqui é uma aplicação diferente. Na hora de a gente criar um realme, eu vou só simular aqui, nós vamos escolher qual é o meio de autenticação, que ele está chamando aqui de client type, que o padrão mais usado aqui vai ser o OpenID Connect, que é essa camada aí fina em cima do AltU, ou posso escolher o SemAltU também, que ele chama dessa forma, que é uma outra forma que é usada de forma bem formal para poder autenticar aplicações.

**[04:00]** Beleza, aí eu dou um nome aqui para ele. Nome, vou colocar assim, new client. Essas outras informações aqui, elas são opcionais. Posso habilitar uma UI para esse client, mas não necessariamente o client vai ter uma UI. Aí eu vou informar aqui algumas informações que eu não quero focar nessa aula. A gente vai vendo com calma durante as próximas aulas. Se eu vou usar um client authentication, nesse caso aqui, porque tem um modo que eu vou me autenticar em background sem nenhum acesso público à web, esse aqui é o acesso público que a gente está habilitando. Aí ele vai me pedir aqui quais são as URLs.

**[04:46]** Já que é acesso público, quais URLs estão autorizadas, porque ele vai fazer toda essa validação aqui. Eu não preciso colocar essas informações agora. Então, tem um novo client que eu posso mudar todas essas informações aqui. Eu não preciso definir ali naquele passo a passo. Fica muito fácil. Então, eu tenho aqui várias informações sobre esse client, a forma que ele se comporta, inclusive quais são as sessões ativas, ou seja, quais usuários estão logados nessa aplicação client através do próprio Key Cloud. Tem os escopos em relação ao próprio OAuth2, as roles que nós podemos criar. Então, vem ali as roles específicas que você pode gerenciar do seu próprio client.

**[05:31]** Credentials, isso aqui tem a ver com o próprio método de autenticação, porque a gente tem os fluxos ali. Se a gente estiver trabalhando... Na verdade, eu até falei errado aqui que ele está com o credential, mas se a gente mudar aqui para client authentication falso, ele vai esconder a aba aqui de cima. Na verdade, client authentication é o privado e não o público. Então, tem ali aquele secret que permitiria que a minha aplicação se comunicasse internamente com o Key Cloud sem que, inclusive, eu necessitasse de um usuário envolvido. Por isso que eu falei que uma aplicação pode ser o próprio usuário, ela pode ser o próprio consumidor. Não precisa de ter um usuário envolvido para poder acessar as informações do Key Cloud.

**[06:20]** Imagina que eu tenha uma aplicação que ela roda inteiramente em background, que ela acessa a API do Key Cloud para poder administrar as informações do Key Cloud via API. Então, essa aplicação pode cadastrar um realm, ela pode gerenciar o próprio realm específico, criar novos usuários, mudar as informações dos usuários, adicionar novos roles e etc. Isso tudo pode acontecer por trás, não precisa de nenhum usuário envolvido. Ao cadastrar esse client, ele vem para cá. Se a gente tivesse colocado ali o endereço dele, ele apareceria aqui e ele é do tipo OpenID Connect. Então, é isso, pessoal. Essa visão geral que a gente tem aqui do Key Cloud, a gente não viu aqui sessions, que são os usuários que estão logados.

**[07:10]** E os eventos, toda vez que acontece alguma coisa no Key Cloud, que esses eventos são logados, eles ficam dentro do próprio Key Cloud, a gente consegue acessar esses eventos também via API. Inclusive, eu até consigo conectar o Key Cloud a um sistema externo de mensageria, como o ReptMQ da vida, já tem isso pronto. Toda vez que publicar-se um evento, quando gerou um novo usuário, gera um evento. Quando aconteceu um erro, gera um evento. Eu publico esses eventos e, sei lá, fico monitorando isso. Ou quando criar um novo usuário, a minha outra aplicação pode escutar esse usuário que foi criado e pegar essas informações e já fazer alguma coisa.

**[07:55]** Tem como fazer muitas coisas aqui com o próprio painel do Key Cloud com o mínimo de programação possível. Até mesmo essa questão da mensageria, você ter que fazer uma modificação, não ter que programar, mas fazer uma configuração no Key Cloud, isso já seria possível. Agora, a ideia nas próximas aulas é que a gente vá vendo como funciona essa autenticação no final das contas. Então, vamos seguir na nossa saga. É isso aí e até a próxima.

---

← [Internacionalização e tradução do admin](../m03-conceitos-basicos/f328-m03-a06-internacionalizacao-e-traducao-do-admin.md) · [A importância do JWT no Open ID Connect](../m04-id-e-access-token/f328-m04-a01-a-importancia-do-jwt-no-open-id-connect.md) →
