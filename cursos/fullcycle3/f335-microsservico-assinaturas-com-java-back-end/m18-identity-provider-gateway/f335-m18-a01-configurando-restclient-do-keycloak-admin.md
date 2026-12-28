---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Identity provider gateway"
aula: 1
titulo: "Configurando restclient do keycloak admin"
duracao: "04:19"
status: transcrita
conteudo_id: 13440
video_id: "1485997f-1d93-46fe-89b4-08938bbc4401"
temas: []
---

# Configurando restclient do keycloak admin

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Identity provider gateway](f335-m18-identity-provider-gateway.md)

← [Implementando paymentgateway mock e finalizando teste de regressão](../m17-ajustes-gerais/f335-m17-a05-implementando-paymentgateway-mock-e-finalizando.md) · [Implementação do createuser](../m18-identity-provider-gateway/f335-m18-a02-implementacao-do-createuser.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula. E bom, na aula de hoje, a gente vai começar finalmente o módulo para configurar o Identity Provider Gateway, que no caso vai ser o Gateway do Keycloak, Keycloak Admin. Diferente do Keycloak de autenticação e autorização, para a gente modificar o nosso realme, a gente precisa se conectar com a parte Admin do Keycloak e é isso que a gente vai fazer, não é mesmo? Então, antes de começar a implementar os nossos métodos, que a gente vai mexer especificamente aqui no Keycloak Identity Provider Client, antes de mexer aqui, a gente precisa fazer umas configurações. Então, a primeira delas é a configuração de REST Client. A gente tem o REST Client do Keycloak, mas a gente precisa de um REST Client específico para o Keycloak Admin.

**[01:01]** Porque poderia ser o mesmo, poderia ser o mesmo, mas a URL muda, porque o do Admin tem um barra Admin na frente. Então, vamos manter separados, mas de qualquer forma você já aprendeu a fazer, você pode fazer o mesmo se você quiser. Mas então, vamos lá. Criei aqui uma Notation para o Admin. Aqui a gente vai fazer a mesma coisa, só que eu vou copiar esse cara e vou colocar aqui embaixo. Então, ele é o Keycloak Admin REST Client. Admin, Admin, aqui embaixo também Keycloak Admin REST Client, Admin, e ele manda as properties do Admin aqui. Beleza, até aí está tudo ótimo.

**[01:56]** Com isso aqui configurado, a gente já vai conseguir injetar o REST Client específico, agora a gente só precisa configurar aqui. Então, aqui a gente tem as configurações do REST Client do Keycloak, agora a gente vai ter a do Keycloak Admin também. Então, a diferença do Admin é que depois do Keycloak Host, ele tem aqui o barra Admin e aí vem Helms igual o outro. A diferença é justamente isso, ele tem esse barra Admin na frente. E a gente até pode ter aqui dentro do Keycloak, que seriam os resources, então a gente até pode ter também o Admin Users URI que é barra Users.

**[02:42]** Então, a gente vai usar isso aqui depois. E lá no próprio Keycloak, a gente tem uma configuração dele, um property dele, a gente pode reutilizar o mesmo aqui. A gente tem o Client ID Secrets, a gente pode ter o nosso Admin Users URI aqui, e aí a gente precisa do nosso OutInsert Getters e Setters aqui pra ele, a gente pode até reutilizar esse cara também. Beleza, então com isso a gente já está praticamente feito aqui no nosso Client, agora a gente consegue injetar o Private Final REST Client.

**[03:28]** E aí a gente tem o REST Client, e aí a gente vai precisar do Private Final Keycloak Properties, e vamos precisar do Private Final Get Client Credentials também pra gente se conectar com o Keycloak. Então, com tudo isso aqui pronto, a gente vai conseguir fazer uma conexão com o nosso querido Keycloak. Então, Objects.RequiresNum. Então, pra essa aula é isso, depois a gente vai vir com uma aula implementando cada método, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Implementando paymentgateway mock e finalizando teste de regressão](../m17-ajustes-gerais/f335-m17-a05-implementando-paymentgateway-mock-e-finalizando.md) · [Implementação do createuser](../m18-identity-provider-gateway/f335-m18-a02-implementacao-do-createuser.md) →
