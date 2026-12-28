---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Autenticação e Keycloak"
modulo: "Fluxo de auth - Resource Owner Password Credentials"
aula: 3
titulo: "Implementando logout"
duracao: "08:27"
status: transcrita
conteudo_id: 11029
video_id: "a444bbbe-4c9e-42ad-951b-320095b6fe8b"
temas: []
---

# Implementando logout

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Autenticação e Keycloak](../f328-autenticacao-e-keycloak.md) › [Fluxo de auth - Resource Owner Password Credentials](f328-m10-fluxo-de-auth-resource-owner-password.md)

← [Implementação do login](../m10-fluxo-de-auth-resource-owner-password/f328-m10-a02-implementacao-do-login.md)

## Transcrição

**[00:00]** Salve Dez, beleza? Continuamos essa saga aqui no Key Cloak e na última aula nós fizemos a implementação do login utilizando o DirectGrant ou o ResourceWarner, PasswordCredentials, trava-língua, mais... Agora nessa aula nós vamos implementar o logout. Inclusive até na última aula eu não fiz, a gente poderia incluir aqui o seguinte né, se eu estou lá no Admin e não estou autenticado, ele vai redirecionar para o login. Esses detalhes acho que já ficou bem claro aqui no curso, mas se eu tivesse um RecUser, simplesmente faria lá o redirecting para o Admin e aqui a gente utiliza o ExpectError. Mas como funciona o logout? Claro que para eu que eu consiga fazer a destruição da autenticação do usuário, eu preciso destruir a minha sessão local, isso está embutido, mas agora aqui esse processo de autenticação aqui que a gente fez, ele vai continuar funcionando.

**[01:14]** Se eu acessar a barra logout, inclusive aqui eu tenho que colocar .user, ele vai fazer o logout. Vamos pegar aqui o browser, vou limpar aqui o meu DevTools, tem que fazer o login aqui novamente. Ao fazer o logout, olha só, ele redirecionou de volta. E no fim das contas, o logout não é só destruir, lá no QCloak, não é somente destruir o cookie lá. Ele vai pegar aquele token access token e vai guardar numa lista de tokens que não estão nem expirados, mas que são inválidos, ou seja, ele foi invalidado. Então esse fluxo aqui, ele não está errado, porém a gente pode fazer um fluxo, já que eu estou escondendo o login do QCloak do usuário, ele nem sabe onde ele está sendo autenticado, eu não. Vou mostrar isso pro usuário também, vou deixar isso aqui comentado como uma forma de lembrar que isso aqui funciona, porém se a gente pegar o refresh token e fazer uma operação de revoke, nós vamos revogar a validade do refresh token, a gente acaba invalidando

**[02:57]** o id token e o access token. Então nós vamos fazer aqui uma requisição confet, será que o co-pilot vai ajudar? Vamos ver. Não, não ajudou. É, não vou desconsiderar, não vou fazer pouco caso aqui dele não. Na verdade é o protocol openid, porém aqui vai ser a operação de revoke. E nós vamos fazer o uso do método post, com os mesmos headers que a gente já está acostumado aqui, o formal URL encoded, e aí que vem o borg que eu já vou passar direto, que é o clientid, que é o mesmo que a gente usou na nossa autenticação, e o token, que aqui vai ser o refresh token, que a gente vai pegar do usuário, do user que eu estou falando, do user da sessão que vai ser armazenado aqui. Então como ele vai falar que não existe, usa aquela mesma estratégia lá do comentário do TypeScript, e aqui a gente converte já de uma vez, não estou colocando uma variável ali, então isso aqui vai ser assíncrono. Aqui eu recebo uma resposta, a gente até que não está fazendo verificações aqui da resposta que é devolvida, é muito importante que a gente saiba se a resposta está ok, porque eu posso receber uma resposta de erro aqui, e eu não consegui fazer esse

**[04:41]** revoke. Às vezes esse token que já está até inválido, e a gente tem uma resposta lá do keycloak que o token já está inválido, então não precisaria me preocupar porque já não dá nem para usar mais o refresh token, a gente já estaria já desautenticado. Então fica aqui o disclaimer, verificar se a resposta está ok, que nesse caso aqui a gente não tem nada para usar da resposta em si, mas ainda no final das contas se faz um session destroy, se destrói a sessão, ele vai pedir lá aquela funçãozinha que a gente usou para fazer o destroy, cadê o destroy? A gente já fez isso aqui no curso, vou pegar ela aqui, então se tiver um erro ali ele mostra e tal, e a gente redireciona aqui para a barra login, para poder fazer a autenticação de volta. Então beleza, deixa eu ver se ele atualizou ali bonitinho, maravilha. Então voltando para cá, vamos fazer o login novamente, está aqui o login, então digita o logout, se a gente não sabe o que está acontecendo por detrás, ele redireciona para o login, se eu tentar acessar o admin ele vai voltar para o login, porque eu não estou mais autenticado. Então nós fizemos

**[06:23]** o revoke, essa operação aqui ela pode ser feita lá no front-end também, é uma operação muito comum quando, por qualquer necessidade, você quer invalidar um token, e esse revoke aqui na verdade ele serve também para o access token, ele é muito útil para o access token, vamos supor que você pegou o access token do Key Cloak e fez alguma operação, mas por questão de segurança você quer destruir, na verdade não é destruir, você quer invalidar aquele access token para que outros não utilizem, você vai gerar um novo ali por questão de segurança, então você vai lá, faz o revoke dele, eu posso passar aqui também, normalmente, pronto, outras pessoas tentarem utilizar, não vão conseguir mais, somente se elas tiverem o meu novo access token, ou se elas tiverem acesso ao meu refresh token, então essa operação é muito usual, em determinados fluxos de comunicação que a gente tem, às vezes eu estou querendo só, muito comum, que você acesse às vezes um endereço, domínio.com, e aí você passa o token JWT, você pode se perguntar, mas tem várias situações que isso é perfeitamente possível, você passa o token aqui, na URL, então isso é muito inseguro, mas você tem que fazer isso para poder trabalhar, e aí logo em seguida que você teve ali o processamento que você queria, faz lá o revoke e mata, por questão de segurança, esse token, foi de bola, então, conseguimos aqui mais um, e eu tenho que tirar

**[08:10]** essa biblioteca aqui, ficou bem mais simples, 110 linhas apenas, então, finalizamos aqui o fluxo mais fácil que a gente tem, dentro dos fluxos ali do Altiuq, que estão dentro do OpenEDConnect, então pessoal, é isso aí, e até a próxima.

---

← [Implementação do login](../m10-fluxo-de-auth-resource-owner-password/f328-m10-a02-implementacao-do-login.md)
