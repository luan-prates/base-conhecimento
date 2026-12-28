---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Keycloak"
aula: 7
titulo: "Realizando a auntenticação do usuário no keycloak"
duracao: "05:59"
status: transcrita
conteudo_id: 11986
video_id: "09306194-7d01-4caf-94b5-2101e8bfa80f"
temas: []
---

# Realizando a auntenticação do usuário no keycloak

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Keycloak](f339-m19-keycloak.md)

← [Middlewares do keycloak no laravel](../m19-keycloak/f339-m19-a06-middlewares-do-keycloak-no-laravel.md) · [Autorização com keycloak](../m19-keycloak/f339-m19-a08-autorizacao-com-keycloak.md) →

## Transcrição

**[00:00]** Então aqui de volta as urls do Kikloke, o que que a gente vai fazer? Nós vamos fazer agora a autenticação do usuário, aquele usuário que a gente acabou de cadastrar. O que eu fiz com aquele usuário, acho que eu não coloquei um password pra ele, eu preciso de um password. Eu vim aqui nesse user, aqui, credentials, vou setar um password, porque sem esse password eu não vou conseguir acessar com ele, porque eu vou utilizar o password e existem outros meios de autenticação do usuário, vou deixar uma senha bem tranquila, 1, 2, 3, 4, 5, 6, vou mostrar aqui pra ver se não está errado, 1, 2, 3, 4, 5, 6, beleza, poderia marcar como temporário, vou deixar ela como fixa, porque temporário é a próxima vez que eu acessar se ele pedir pra trocar, então vou deixar como fixa, salvei, save password, aí, lembrando que eu posso usar tal password, posso remover esse password, posso colocar outros password, veja que são infinitas possibilidades aqui com o Kikloke, beleza, então está feito isso, e agora o que a gente vai fazer, autenticação com esse usuário, utilizando o e-mail dele e o password, pra autenticação, o endpoint é esse daqui, OpenID Connect, ALF, ou é o Token, enfim, a gente vai testar agora pra ver qual que é, acho que esse ALF aqui mesmo, vou copiar esse endpoint, e vamos no Postman e começar a nossa brincadeira, vou duplicar esse cara aqui, só pra pegar os mesmos headers ali, o verbo HTTP POST, a URL é essa, e eu vou simplesmente mandar pra gente ver se é essa URL mesmo, só que não tem um content type, é esse daqui ou é o Token, na realidade é o Token, sempre confundo, Token, beleza,

**[01:54]** então o que a gente vai fazer, vamos ir no Buddy e passar algumas informações, vamos passar aqui um, esse formato aqui, www.form.url.encoded, vou chamar primeiramente o que a gente passa, o grant type, pra falar o tipo de autenticação que eu vou fazer, esse grant type vai ser password, já que o meu usuário é autenticação com password, vamos mandar, ver o que é que eu vou fazer, agora já está falando aqui, já mudou o erro, as credenciais estão inválidas, está faltando aqui o nosso client, então vamos pegar o nosso client, qual que é o client que a gente criou, vamos copiar aqui o ID do nosso client, o client ID, eu passo o client ID, já tem que mudar o erro, está faltando agora o nosso username, então vamos colocar o nosso username, qual que é o username, o email do meu usuário, no caso se eu não me engano eu chamo o user, deixa eu conferir lá o email do usuário, tem aqui o nosso users, aqui o email do meu usuário, e agora ele pediu o nosso password, as credenciais estão inválidas, porque eu não passei o nosso password, então eu passo o nosso password e vamos ver, aqui, gerou o meu token bonitinho, bonitão aqui o nosso token, aqui o tempo

**[03:34]** de expiração dele, o tempo de expiração dele está baixo, depois a gente pode aumentar que está apenas 300 milissegundos, vou abrir aqui o site do JWT, qual para a gente validar esse token, a criptografia dele é o RS256, esse daqui, o algoritmo, colo o nosso token aqui, e tem todas as informações dele, então está aqui o algoritmo, o tipo dele, o case desse carinha, o tempo de expiração, está aqui todas as roles, aqui é o que a gente precisa, veja que ele trouxe as roles, então com base nessa informação aqui a gente vai conseguir limitar ou não acesso dele, eu vou verificar dentro das roles desse cara, ele tem essa API catálogo de vídeo, tem, então autoriza o acesso, não tem, não autoriza, e tem mais outras informações do payload também, como por exemplo, o próprio user do usuário, nome, enfim, as informações desse carinha, então veja que já está funcionando, gerou para mim um token bonitinho, e eu já consigo então acessar, então para validar agora, o que é que a gente vai fazer, vou voltar aqui, vou tentar acessar, ele não vai permitir, agora a gente pode vir aqui nos próprios headers, ou eu poderia vir obviamente e passar esse cara de forma manual, eu posso vir aqui em alfa, ele vem no header e passa assim, autorization, passo autorization, bidder, e eu colo o token, isso vai dar certo, vai permitir o acesso, olha lá, já listou, ou eu posso vir aqui também, o push me permite

**[05:15]** fazer isso, então eu volto aqui, no alfa, eu passo aqui um bidder, fica mais fácil, cadê, bidder token, e aqui eu simplesmente passo o nosso token, já permite o nosso acesso normalmente, então veja que já está funcionando a nossa dinâmica, o usuário já consegue acessar, agora o que a gente tem que fazer é a parte de ACL, para garantir que somente usuários que tem aquela permissão API, API vídeo, que se não me engano, qual que é o nome da permissão aqui, API catálogo de vídeo, vai conseguir ter acesso ao nosso microserviço, não basta estar autenticado, precisa estar autenticado e autorizado a acessar esse microserviço, exatamente essa dinâmica que a gente vai trabalhar na nossa próxima aula, então é isso aí e bora lá!

---

← [Middlewares do keycloak no laravel](../m19-keycloak/f339-m19-a06-middlewares-do-keycloak-no-laravel.md) · [Autorização com keycloak](../m19-keycloak/f339-m19-a08-autorizacao-com-keycloak.md) →
