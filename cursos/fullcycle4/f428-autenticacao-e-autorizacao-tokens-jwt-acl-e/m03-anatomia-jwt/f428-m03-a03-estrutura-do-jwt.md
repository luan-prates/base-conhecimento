---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "Anatomia JWT"
aula: 3
titulo: "Estrutura do JWT"
duracao: "07:33"
status: transcrita
conteudo_id: 15627
video_id: "c52dfd33-35bc-45da-90c8-ff314e8e6582"
temas: []
---

# Estrutura do JWT

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [Anatomia JWT](f428-m03-anatomia-jwt.md)

← [O que e o JWT](../m03-anatomia-jwt/f428-m03-a02-o-que-e-o-jwt.md) · [Header](../m03-anatomia-jwt/f428-m03-a04-header.md) →

## Transcrição

**[00:00]** Já dissemos na aula anterior que o JWT é composto por três partes, cabeçalho ou header, reivindicações ou climbs, também podemos chamar de payload, e a assinatura ou signature. Vamos ver isso na prática. Podemos definir do lado direito as informações do token. As duas primeiras partes são objetos JSON e são codificados em Base64 URL. São objetos JSON e são codificados em Base64 URL. É importante saber a diferença entre Base64 e Base64 URL, porque o Base64 URL não tem os caracteres, mas o sinal da divisão, a barra, e o sinal de igual. Ele é ideal para o uso em URLs, porque não teremos problemas com caracteres especiais.

**[00:52]** Tudo é codificado em Base64 no JWT, porque seria um problema trafegar um JSON com chaves e outros caracteres contidos no próprio JSON através da web. Inclusive, o Base64 é muito usado no envio de e-mails com anexo. Os anexos são codificados com Base64 é muito usado no envio de e-mails com anexo. Os anexos são codificados com o Base64 porque além de facilitar o transporte, torna o arquivo uma string e tente também a diminuir o tamanho do arquivo. O Base64 é um método de codificação reversível, ou seja, facilmente qualquer pessoa pode pegar esse token e usar qualquer ferramenta para codificá-lo. Por isso, não devemos colocar informações sensíveis no token JWT, como senhas, chaves e etc. O JWT é seguro, mas não é criptografado.

**[01:38]** Ele é assinado através da terceira parte que está aqui em azul, que é o signature, e aqui embaixo nós conseguimos definir como que essa assinatura é gerada. Então, qualquer um pode ver o que se tem dentro dele. Essa terceira parte que é a assinatura é gerada a partir das informações do cabeçalho. Então, aqui nós vemos o algoritmo, que é o HS256, que é o algoritmo ao qual esse token foi assinado. Essa verificação está utilizando o HMEC mais SHA256, que é essa abreviação aqui do HS256. Então ela vai delimitar uma chave secreta, que é a chave para assinatura do token, que nesse caso é somente conhecido por quem emite o token.

**[02:27]** Ele pode emitir novos tokens, como também consegue verificar se esse token aqui foi de fato assinado com essa chave secreta. Aqui embaixo, nessa parte do JWT.io, inclusive nós conseguimos gerar novos tokens, porque aqui em cima vai ser só a decodificação para verificar a validade dele, se eu chego aqui e mudo a chave secreta, está vendo que no final aqui está 30, se eu acrescentar qualquer outra coisa, a assinatura muda. As duas partes anteriores permanecem a mesma coisa. O que vale a assinatura, o que garante que esse token foi emitido com essa chave secreta é exatamente essa parte aqui também que está codificada com o Base64.

**[03:12]** Vamos ver um exemplo prático de como gerar um JWT. Isso pode ser feito em qualquer linguagem de programação. Vamos ver como funciona no próprio JavaScript. Então nós temos que definir primeiro o header, qual algoritmo, tipo do token. Então mais uma vez vamos utilizar o HS256 com o tipo JWT. Aí no payload, onde nós temos todas as reivindicações, é aqui que nós colocamos o que é necessário, nome do usuário, e-mail, qualquer informação que não seja sensível. E esse sub aqui é uma informação, é um clime nativo, identifica usuário, subject. Depois nós vamos falar mais sobre isso. Aí aqui embaixo temos a chave secreta, que obviamente tem que ser mais forte do que isso, uma chave com muito mais caracteres para que as pessoas não consigam adivinhá-la facilmente.

**[04:03]** as pessoas não consigam adivinhá-la facilmente. Então, o header vai ser codificado em JSON, porque aqui ele está como objeto JavaScript, então esse trecho faz ele virar um JSON string, e é aplicado o Base64 URL. O Base64 URL, na verdade, é só a aplicação do Base64, e aqui está uma das formas de fazer isso com JavaScript, usando esse buffer, e é aqueles três caracteres nós vamos ter que pegar. Se tiver igual, tira. Se tiver mais, substitui por traço. Se tiver a barra da data, substitui por underscore. Então, eu tenho aqui o base64 do header, base64 do payload. Aí, a assinatura vai ser a aplicação desse algoritmo HMEC com o SHA256, passando a chave secreta e assinando o header.payload.

**[05:00]** Então, vamos supor que a gente teria algo assim ponto mais o payload aqui, isso vai ser assinado gerando bytes com esse digest aqui, mas aí vai ser passado por base64.url e aí nós vamos ter a assinatura e o token final é a junção do header, do payload e da assinatura. Então nós podemos fazer a execução aqui deste exemplo, claro que depois eu tirar esse lixo que eu acabei acrescentando aqui, e está aqui o nosso token. Então olha que interessante, se a gente chegar aqui lá na página do JWT.io, eu vou colá-lo aqui. Ele já está falando que é válido, é um JWT válido, mas a assinatura está inválida. Por quê?

**[05:45]** A assinatura é essa frase. E a gente especificou minha chave secreta. Pronto. Está vendo? Então ele conseguiu validar o token. Nós conseguimos nos certificar que esse token foi gerado justamente com essa chave secreta. Aqui podemos ver como que se dá a validação de um JWT. Acabei de receber um JWT no meu sistema, como que eu faço para verificar se ele é válido? Então a primeira coisa é pegar o token e fazer um split, para que a gente possa separar as três partes. Assim é feito com o JavaScript. partes. Assim é feito com JavaScript. Então, nós podemos pegar as duas primeiras partes, o header e o payload, e fazer mais uma vez a nova assinatura. Então, eu posso comparar a assinatura do token que chegou, mais a assinatura que eu acabei de extrair do header e do payload. Então, se essas assinaturas forem iguais, o token é válido, caso contrário, inválido.

**[06:49]** Então, vamos fazer a execução do nosso exemplo maisave secreta, sempre nós vamos ter o mesmo resultado. Exatamente por conta disso, nesse caso do algoritmo HS256, é muito importante que a chave secreta, sendo uma string, que ela seja muito grande para poder evitar que alguém adivinhe, que alguém faça um brutal force ou algo do tipo. Este é apenas um exemplo simples. Mais à frente nós vamos falar mais sobre isso, com mais informações do próprio token e essa chave secreta e formas de fazer essa verificação do token.

---

← [O que e o JWT](../m03-anatomia-jwt/f428-m03-a02-o-que-e-o-jwt.md) · [Header](../m03-anatomia-jwt/f428-m03-a04-header.md) →
