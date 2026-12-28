---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "Segurança e boas práticas"
aula: 3
titulo: "RS256 as HS256 Attack"
duracao: "06:30"
status: transcrita
conteudo_id: 15807
video_id: "203b45dd-ba5d-4fd9-90be-9fd94e4b99b4"
temas: []
---

# RS256 as HS256 Attack

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [Segurança e boas práticas](f428-m09-seguranca-e-boas-praticas.md)

← [Weak HMAC Attack](../m09-seguranca-e-boas-praticas/f428-m09-a02-weak-hmac-attack.md) · [None attack](../m09-seguranca-e-boas-praticas/f428-m09-a04-none-attack.md) →

## Transcrição

**[00:00]** Vamos falar do ataque RS256 as HS256 ou RS256 como um HS256. Esse ataque acontece quando utilizamos um RS256, nós vamos ter um certificado público-privado, público-valido dos tokens e o privado gera novos tokens, como nós temos aqui. público validos tokens e o privado gera novos tokens, como nós temos aqui. Nós dissemos lá para trás do curso que não tem problema nenhum vazar o certificado público, porque não se consegue emitir novos tokens que vai romper com a nossa validação. Então, esse certificado público pode ir para qualquer lugar. As aplicações se tornarem apenas validadores dos nossos tokens. E acontece que, às vezes, nós temos ferramentas de autenticação, às vezes pode ser a sua aplicação, mas mais nessas ferramentas de autenticação que acaba se vazando o certificado público.

**[01:04]** e vazando o certificado público. Então, essa ferramenta de autenticação normalmente, ela não está vulnerável a esse ataque, mas a sua aplicação que vai fazer a validação com esse certificado público vai. Vamos fazer o seguinte aqui, tá? Eu vou comentar essas linhas aqui por enquanto. Eu vou rodar esse script aqui, tem que estar na pasta JWT. Então, eu tenho o meu novo algoritmo, RS-256, que acabou gerando esse token. E aí, aqui nós podemos verificar na parte do decoder, que é o RS256, tem o name que eu coloquei só para ter um public client. Ok.

**[01:57]** Então eu sei que uma aplicação que não vai ser essa aplicação, é um servidor de identidade que é mais seguro, ela vai fazer essa validação sozinha. E aí, quando nós vamos estabelecer aqui o Verify, passando o token, é passado o certificado público. E muitas aplicações vão esquecer de colocar qual é o algoritmo. Não vai ter nada aqui. Então, vão ter muitas bibliotecas, e por isso que você tem que fazer uma validação disso, que ela vai aceitar o que está no header alguém como referência do algoritmo de validação do token, que foi usado ali para poder assinar ele.

**[02:52]** Então, se vem HS256, ela vai aceitar como HS256. Se é RS256, ela vai aceitar como RS256. Então, como o certificado público vazou, ele está sendo usado dessa forma sem algoritmo, se nós chegarmos aqui com esse token, aqui na parte de encoder, aqui embaixo, eu vou mudar para HS256. E aqui, pelo hoje, eu posso acrescentar alguma coisa dependendo do que eu quero, como eu quero atacar, estar autenticado e etc. E na parte da assinatura, eu passo certificado público. Então, na verdade, esse certificado público é o meu secret do RS256.

**[03:41]** Então, eu tenho esse novo token que foi gerado aqui. Como esse outro que eu já tinha colocado no comentário. RS256. Então eu tenho esse novo token que foi gerado aqui, como esse outro que eu já tinha colocado no comentário. Então imagina que você está passando esse token na requisição HTTP, a sua biblioteca pode deixar passar, porque ela vai considerar RS256 como referência por causa do header e não o RS256 aí nós vamos ter o payload enfim, o sistema está vulnerável, o atacante pode simular o que ele quiser, ao fazer a execução com esse JSON Web Token, ele já está calejado disso, ele não está aberto a essa vulnerabilidade. Porque quando ele vai verificar a chave que foi passada, se você não está passando nenhuma opção aqui, então ele vai tentar validar com esses algoritmos, que todos vão envolver essas questões de chave pública e privada.

**[04:47]** Ele vai retornar aqui o algoritmo inválido, inclusive é interessante o que ele faz, aqui em cima ele vai verificando. Ah, é secret, então ele considera o RS256, caso contrário, ele vai chegar aqui nesse else e essa variável aqui vai ter somente aqueles algoritmos ali. Então, a gente não consegue fazer isso, mas de qualquer forma, a lição que fica aqui é que nós não podemos confiar, apesar que a gente fala que o token JWT é seguro, mas nós não podemos confiar que o token delimite qual é o algoritmo de criptografia. É a minha aplicação que deve especificar. Se você trabalha com mais de um, então especifique esses. Não deixe que a sua biblioteca extraia essa informação.

**[05:34]** Tá? Nós podemos também ter o ataque do non, que nós vamos ver depois. A gente já viu o algoritmo non para poder gerar um token. não vai ser tão usual assim, mas pode acontecer também mas é justamente essa situação de nossa aplicação deixando o token controlar qual é o algoritmo que ela vai ser que vai ser utilizado, tá? Então fica aqui sempre essa lição, mas por sorte essa lib ela não tem essa vulnerabilidade. Aqui a gente coloca, nunca deixe o token determinar qual algoritmo usar para verificar a assinatura.

**[06:22]** verificar a assinatura. A informação vai estar lá, mas nós podemos cair no balaio de gato, né?

---

← [Weak HMAC Attack](../m09-seguranca-e-boas-praticas/f428-m09-a02-weak-hmac-attack.md) · [None attack](../m09-seguranca-e-boas-praticas/f428-m09-a04-none-attack.md) →
