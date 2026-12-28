---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "Anatomia JWT"
aula: 1
titulo: "Historia do JWT"
duracao: "03:30"
status: transcrita
conteudo_id: 15625
video_id: "ec1aa546-cd67-4592-b576-edaac33dd00b"
temas: []
---

# Historia do JWT

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [Anatomia JWT](f428-m03-anatomia-jwt.md)

← [Autenticação na Web](../m02-introducao-a-autenticacao-e-autorizacao/f428-m02-a06-autenticacao-na-web.md) · [O que e o JWT](../m03-anatomia-jwt/f428-m03-a02-o-que-e-o-jwt.md) →

## Transcrição

**[00:00]** Vamos falar um pouco sobre a história do JWT. Precisamos pensar que antes do JWT existir, tínhamos já vários métodos de autenticação, como já vimos no capítulo anterior. Basic, ALF, Digest, ALF, Sessão e Cookie, etc. Mas todos esses métodos tinham suas limitações, como expor a senha, obrigar o cliente a trabalhar com o cookie ou manter o estado da sessão no servidor, além de não serem inflexíveis para qualquer tipo de cliente. A web foi crescendo, APIs começaram a ser criadas e um mundo de aplicações de terceiros começaram a comunicar entre si. Sessão e cookie exigiam browser, basic alphadigest ou deix a senha exposta ou limitava o controle do servidor com o para multi-factor authentication, CAPTCHA e etc.

**[00:50]** Então, precisávamos de um método de autenticação que fosse seguro, flexível e independente. A autenticação por tokens era a resposta. Entretanto, antes do JWT se usava os chamados tokens opacos, que eram tokens gerados pelo servidor, sem nenhuma informação contida nele e sem um padrão de mercado. Cada um gerava seu token e o armazenava no servidor de alguma forma. Assim, o servidor precisava guardar o estado da autenticação do usuário e, em toda requisição, a aplicação precisava verificar se o token existia em seu storage. O token opaco deixava e deixa a comunicação mais flexível, pois é compatível com qualquer tipo de cliente, mas tem a questão de manter o estado.

**[01:37]** Compartilhar esse token com terceiros não é eficiente, porque eles não podem verificar se o token é válido. Vão precisar recorrer sempre a quem gerou o token e etc. Mas para o final dos anos 2000, com a popularização do REST e também do JSON, algumas empresas como a Microsoft e vários especialistas com ênfase para o Mike Jones começaram a discutir um padrão de tokens para resolver os problemas que conversamos acima. Foi aí que em 28 de dezembro de 2010, o padrão JWT foi publicado, um padrão de tokens que usava o formato JSON. Mas somente em 2015 que o padrão foi oficializado pela IETF, na RFC 7519.

**[02:25]** O JWT faz parte da família do ROSÉ, ou a gente pode falar JUSÉ. Não é brincadeira, é a sigla para JSON Object Sign and Encryption, que inclui todos os padrões para o JWT. Vamos falar mais disso à frente. A partir daí, o JWT começou a ser amplamente adotado pelas empresas e a fazer parte de vários padrões de mercado como O2, OpenEdge Connect e etc. Não conseguimos mais imaginar uma API REST sem JWT, não é mesmo? O JWT não é perfeito, também tem os seus trade-offs, mas em essência, pela primeira vez, tinha nascido um padrão para ajudar na autenticação entre sistemas que não ferisse o DNA do protocolo HTTP, que é ser stateless.

**[03:18]** Vamos dizer assim, com o JWT temos uma comunicação 100% stateless. A partir disso, colhemos os frutos de uma comunicação mais eficiente, mais segura e mais escalável.

---

← [Autenticação na Web](../m02-introducao-a-autenticacao-e-autorizacao/f428-m02-a06-autenticacao-na-web.md) · [O que e o JWT](../m03-anatomia-jwt/f428-m03-a02-o-que-e-o-jwt.md) →
