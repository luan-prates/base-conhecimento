---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Autenticação e Keycloak"
modulo: "ID e Access Token"
aula: 1
titulo: "A importância do JWT no Open ID Connect"
duracao: "06:38"
status: transcrita
conteudo_id: 10920
video_id: "dbfd25ea-3cf2-4410-a553-86a4b9539908"
temas: []
---

# A importância do JWT no Open ID Connect

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Autenticação e Keycloak](../f328-autenticacao-e-keycloak.md) › [ID e Access Token](f328-m04-id-e-access-token.md)

← [Clients](../m03-conceitos-basicos/f328-m03-a07-clients.md) · [Gerando um access_token](../m04-id-e-access-token/f328-m04-a02-gerando-um-access-token.md) →

## Transcrição

**[00:00]** Salve, Dez, beleza? Continuando essa saga aqui no KeyCloak, agora nós vamos conhecer os tokens que o KeyCloak trabalha, porque sem esses tokens, a gente não consegue garantir, não consigo informar para outras aplicações, e nem mesmo se eu quiser acessar a API do KeyCloak, que eu estou autenticado. Então, nós temos aqueles dois tokens que nós vamos vendo nas próximas aulas, que é o ID token e o Access token, mas nessa aula aqui eu não quero falar muito sobre esses tokens. Eu quero falar sobre qual é o formato desses tokens. Os dois são baseados no nosso tão famoso JWT, os JSON Web Tokens. E aqui no site da Auth0, um site que acho que a internet inteira deve utilizar para poder inspecionar um token facilmente, que é o JWT.io, nós temos um cenário de como que é um JWT.

**[00:55]** Talvez você esteja aqui nessa aula, você já trabalha com o JWT, já seja chuveiro molhado, mas algumas pessoas não têm esse conhecimento sólido, e também eu tenho certeza que essa aula vai agregar muitas coisas para você que já trabalha com o JWT. Por que o JWT é escolhido, na verdade, para o OpenID Connect? Essa é a questão. Se você for trabalhar com o OpenID Connect em outra ferramenta que não é o KeyCloak, também você vai encontrar ID Token e Access Token no formato de JWT. Então, o formato que deu muito certo para a web e uma das principais características que permite que um token JWT seja muito útil é o que a gente fala da característica de ser autocontido.

**[01:46]** É porque quando nós pegamos o token, que é dividido em três partes, a gente tem header, o payload, que são os dados do próprio token, e a assinatura, as informações que nós precisamos referente àquela autenticação e até algumas coisas de autorização, elas já estão presentes no próprio token. Porque esses três pedaços aqui, exceto o último que é a assinatura, mas os dois pedaços, eles condensam via Base64, que a gente pega um JSON, pega o header em JSON, converto para um Base64. Pega o payload, que é um JSON, converto para um Base64.

**[02:33]** As informações estão ali, as informações não são privadas. Claro que a gente não vai chegar a colocar nenhuma informação sensível, não é nem um pouco recomendado, isso representa um risco enorme de segurança, porque qualquer pessoa que pegar esse token, ela pode acessar essas informações. Mas o ser autocontido, você já coloca todas as informações ali, eu posso buscar essas informações no servidor de autenticação, alguma questão mais específica, mas elas já estão presentes no próprio token. Então, outros formatos de token, quando se usava o alt.to lá atrás, você tinha ali o access token, que era um hash, aquele hash era apenas para poder representar a informação da autenticação, mas você não conseguia extrair nada daquilo.

**[03:23]** Então, o JSON, o WebToken, se difere dos outros por causa disso. Além disso, ele é um formato de token que não necessariamente, somente o servidor de autenticação consegue verificar a autenticidade desse token. Porque uma vez que eu tenho um JSON WebToken, essa parte aqui da assinatura, a gente fala como se fosse o carimbo ali de firma do cartório reconhecendo a assinatura. Se eu trabalhar com um formato de um certificado, a gente tem chave pública e chave privada, alguém com acesso à chave pública, que não tem problema, todo mundo pode pegar uma chave pública de um certificado, eu consigo verificar se de fato esse token aqui foi gerado através daquele certificado.

**[04:20]** Então, eu consigo verificar a autenticidade desse token sem ter a necessidade necessariamente de bater lá no meu servidor de autenticação. Então, de modo geral, o JWT fez sucesso na web, é mais do que consolidado para usar em APIs REST e tudo mais. Então, é o formato dos tokens que a gente trabalha ali no Keycloak. Então, eu não vou mostrar aqui na aula como a gente gera um novo token JWT, que a gente consegue fazer isso em qualquer linguagem de programação, mas se você chegou aqui na aula e você não sabe o que é o JWT, são os três pedaços, os dois primeiros com base64 e depois a assinatura que também é aplicado base64, mas a gente tem aqui um algoritmo criptográfico.

**[05:10]** Através do header do token, eu sei exatamente qual é o tipo de criptografia. Eu posso usar uma chave que pode ser uma string, que somente eu sei que eu consigo emitir novos tokens e se eu quiser mais segurança, eu gero um certificado. E através desses certificados convencionais, a gente tem a chave privada, a chave pública. Com a privada, eu consigo emitir novos tokens e com a pública, eu consigo verificar se esse token foi gerado pela chave privada. E esse certificado público, ele pode ficar disponível para toda a web. Inclusive, isso é interessante, porque quando a gente quiser trabalhar com uma API Gateway ali no nosso sistema de microserviços, ela pode se conectar no Keycloak ou na ferramenta de OpenEDConnect, porque vai ter o manifesto ali da chave pública.

**[06:05]** Então, a API Gateway já consegue validar os tokens sem nem mesmo ficar batendo toda hora no Keycloak. Então, isso é muito efetivo. Então, toda essa questão do OpenEDConnect foi criado para ser um padrão intercambiável para eu conseguir comunicar entre as aplicações independente da linguagem de programação. Maravilha, pessoal! Então, nas próximas aulas, nós vamos ver na prática como que a gente obtém esses tokens ali do Keycloak. Então, é isso aí e até a próxima.

---

← [Clients](../m03-conceitos-basicos/f328-m03-a07-clients.md) · [Gerando um access_token](../m04-id-e-access-token/f328-m04-a02-gerando-um-access-token.md) →
