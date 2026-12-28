---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Autenticação"
aula: 8
titulo: "Criando permissão administrativa no Keycloak"
duracao: "06:31"
status: transcrita
conteudo_id: 12212
video_id: "dd24487c-a56e-4c70-a647-586f03d62df6"
temas: []
---

# Criando permissão administrativa no Keycloak

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Autenticação](f344-m27-autenticacao.md)

← [Melhorando e usando guardião na API](../m27-autenticacao/f344-m27-a07-melhorando-e-usando-guardiao-na-api.md) · [Criando guardião para permissão administrativa](../m27-autenticacao/f344-m27-a09-criando-guardiao-para-permissao-administrativa.md) →

## Transcrição

**[00:00]** Salve das belezas! Conte na nossa saga aqui no nosso CodeFlix assumindo o catálogo. Agora vamos pensar sobre a autorização, porque a autenticação estando feita, nós temos que pensar que vão existir categorias de usuários no nosso sistema. Vão ter usuários administrativos, a princípio, e os assinantes. Por enquanto, a gente não está lidando com os assinantes, mas vamos pensar que todo mundo vai utilizar o Key Cloak para se autenticar. E da forma que está ali, se eu tenho o assinante autenticado, ele vai conseguir acessar a minha API administrativa. E isso é uma falha, uma falha bem grande. Então, nós precisamos criar uma regra de autorização, permitindo que somente usuários administrativos consigam acessar a nossa API.

**[00:49]** E a gente vai usar o Key Cloak para isso. Então, vamos lá! Dentro do Key Cloak, nós temos muitas formas de trabalhar com autorização. A gente pode trabalhar com RBAC, pode trabalhar com uma série da vida. Tem a parte, inclusive, de authorization que você coloca dentro dos clients. Enfim, existem vários níveis. O que a gente precisa aqui é apenas relacionar o usuário com uma role administrativa. A gente não tem permissões mais apuradas, mais específicas. Tipo assim, não, tem o admin, mas ele não pode excluir vídeo, por exemplo. Então, nós podemos usar aqui o Helm Roles.

**[01:39]** Que são roles, são papéis que são globais no Helm. Eu posso também criar grupos que pode associar com essas Helm Roles. Aí eu tenho as permissões dos clients. O client lembra sempre que é associado a uma aplicação. Eu posso ter as roles aplicadas ao client. O que ele pode fazer ali naquele client, naquele outro. Então, tem as permissões específicas. Mas, para o nosso caso aqui, uma permissão genérica de Helm já é mais que suficiente. Então, eu vou criar aqui uma permissão, uma role, que eu vou chamar de Admin Catalog. Vocês viram isso lá no Generate Token.

**[02:29]** Vai ficar claro porque eu estou colocando esse nome. É um nome que pode ser qualquer coisa. Eu vou colocar esse nome aqui. E eu posso colocar role que define autorização para usar a parte administrativa do CodeFlix. Essa role pode ter atributos personalizados. Que aí é um chave-valor que você pode colocar como você quiser. E aqui nós temos os usuários que estão relacionados com essa role. Não tem nenhum usuário no momento. Então, eu posso ir lá para usuários.

**[03:14]** Eu tenho aqui o meu usuário. E na parte de role mapping, eu posso atribuir a role para ele. Então, está vendo aqui. Inclusive, essa parte de description, se eu quiser fazer uma tradução, eu posso criar uma tag para ela. E esse, por exemplo, role-offline-access, ele ficaria no lugar. E traduziria um monte de linguagem também. Então, eu faço aqui a atribuição para ele. Show de bola. Então, voltando lá na role, vamos ver se ele está bonitinho lá. Está aqui o meu usuário. Agora, vamos pegar aqui. Vamos gerar um novo token no QCLOKE.

**[04:07]** Está aqui a parte de geração de token. Então, eu pego esse token e quero inspecioná-lo lá no JWTIU. Aqui no payload, nós temos as informações padrões de um JWT. Mas, daqui para baixo, são informações do QCLOKE. Então, eu tenho a parte de resource access, que é mais específica. Eu consigo delimitar permissões. Pode criar, pode atualizar. A gente pode fazer coisas desse tipo aqui nessa parte. Então, eu não tenho que mexer com ela. E tem a parte de realm access, que são as permissões que ele vai ter ali no realm, mas que a gente está usando conceitualmente para poder nos ajudar a restringir ali o acesso administrativo.

**[05:04]** Então, ele coloca ali já a role que está associada com o usuário. Então, no final das contas, fora a questão básica aqui do token, eu poderia validar... É, na verdade, acaba sendo validado. O tempo de expiração pode ser validado, outras coisas também. O que eu preciso, na verdade, para autorização, é somente esse formato aqui de dados. E eu posso gerar esse formato. Não preciso ficar dependendo do QCLOKE. Por isso que eu falei com vocês que não é necessário. Então, por isso que eu coloquei exatamente dessa forma aqui. Porque ele vai vir lá com o realm access roles, mas a minha role. Então, eu já vou ter, no momento que eu gerar esse token aqui, node generate token, a gente pode pegar esse token e jogar ele pra cá.

**[06:05]** Então, ele vai ter lá o meu realm access. Por isso que a gente não precisa do QCLOKE. Então, show de bola. Uma vez que a gente tem essa configuração feita, nós vamos, na próxima aula, criar o guardião, vai ser mais um guardião, pra poder descrever essa processão aí de autorização, pessoal. Então, vamos seguir na nossa saga. É isso aí e até a próxima.

---

← [Melhorando e usando guardião na API](../m27-autenticacao/f344-m27-a07-melhorando-e-usando-guardiao-na-api.md) · [Criando guardião para permissão administrativa](../m27-autenticacao/f344-m27-a09-criando-guardiao-para-permissao-administrativa.md) →
