---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Agregado user idp"
aula: 2
titulo: "Criando o gateway de identityprovider"
duracao: "02:27"
status: transcrita
conteudo_id: 13213
video_id: "410394a0-c176-4d0d-ad12-c4bf30e619ee"
temas: []
---

# Criando o gateway de identityprovider

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Agregado user idp](f335-m07-agregado-user-idp.md)

← [Criando a entidade user](../m07-agregado-user-idp/f335-m07-a01-criando-a-entidade-user.md) · [Adicionando presenter a estrutura de caso de uso](../m08-usecases-account/f335-m08-a01-adicionando-presenter-a-estrutura-de-caso-de-uso.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula. E bom, dando continuidade aqui ao nosso agregado, entre aspas, de Identity Provider, a gente criou o nosso user, criamos o grupo ID, o Value Object, agora a gente vai criar o Gateway, que vai dar acesso ao Identity Provider mesmo. Vamos chamá-lo de Identity Provider Gateway, ele é uma interface e ele tem alguns métodos, o primeiro deles é o que retorna um User ID chamado Create, e ele recebe justamente o User, depois a gente vai ter dois métodos que é Add User to Group, que recebe um User ID, e um Group ID, lembra que eu falei pra vocês? E ele vai ter também um Remove User from Group. Basicamente isso, essa é a nossa interface.

**[01:22]** Agora que ficou mais claro o Group ID, é porque, vamos lá, vamos lembrar um pouco aqui do caso, a gente tem uma conta, a conta é a abstração que a gente usa pra representar o nosso usuário, essa abstração que é do nosso domínio, ela utiliza um Identity Provider externo, que está fora do nosso domínio, é um serviço que a gente usou no caso do Kikoken, é um serviço que tem muitas coisas já prontas, então, gerenciamento de grupos, gerenciamento de usuário, permissionamento, autenticação, etc, então faz sentido a gente usar esse Identity Provider pra ganhar agilidade na construção do nosso produto. E aí a gente tem a Subscription, a assinatura, que é quando a Subscription para o usuário for paga com sucesso, a gente vai adicionar o usuário ao grupo de Subscribers. Quando der um problema no pagamento, expirar, o cara cancelar, a gente remove o cara do grupo de Subscribers. Então, é por isso que existem esses dois metodos aqui que a gente vai utilizar mais pra frente. Bacana? Então é isso, vejo vocês na próxima aula.

---

← [Criando a entidade user](../m07-agregado-user-idp/f335-m07-a01-criando-a-entidade-user.md) · [Adicionando presenter a estrutura de caso de uso](../m08-usecases-account/f335-m08-a01-adicionando-presenter-a-estrutura-de-caso-de-uso.md) →
