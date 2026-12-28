---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "Anatomia JWT"
aula: 4
titulo: "Header"
duracao: "04:15"
status: transcrita
conteudo_id: 15628
video_id: "267b54bb-9766-4b83-9e2d-5e28c001f3db"
temas: []
---

# Header

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [Anatomia JWT](f428-m03-anatomia-jwt.md)

← [Estrutura do JWT](../m03-anatomia-jwt/f428-m03-a03-estrutura-do-jwt.md) · [Payload](../m03-anatomia-jwt/f428-m03-a05-payload.md) →

## Transcrição

**[00:00]** Vamos falar um pouco sobre o cabeçalho do JWT, a primeira parte do token. O cabeçalho é a primeira parte do token, contém o tipo do token e o algoritmo de criptografia usado para assinar o token. O cabeçalho é codificado em Base64RL, como vimos na aula anterior, e é a menor parte do token. O header é composto de duas propriedades principais, o ALG e o TIP. Utilizando a especificação da família Rosé, é aqui que entra a especificação do JWA ou JSON Web Algorithms, que define os algoritmos ou os padrões de algoritmos de criptografias que serão usados no token. Já o JWE, JSON Web Encryption, se necessitamos criptografar o conteúdo que está dentro do próprio token, como o JSON ali no payload.

**[00:52]** E o JWS, JSON Web Signature, se necessitamos assinar o token. Claro que sempre iremos querer um token assinado para ter mais segurança, mas podemos ter um token sem assinatura. Isso é usado em situações mais específicas que não precisam de segurança, ou se você quer gerar um token auxiliar para poder trocar informações de forma mais flexível com outras aplicações. O ALG é o algoritmo de criptografia usado para assinar o token, como o HS256, RS256 e etc. Nós temos vários algoritmos definidos lá pela JWA. Esse algoritmo é usado para gerar a assinatura do token e também informa como devemos verificar essa assinatura. Cada algoritmo tem suas vantagens. Este padrão, HS256, é na verdade o HMEC, que é o acrônimo para Hash Based Message Authentication Code, mais o SHA256, que é o acrônimo para Hash Based Message Authentication Code, mais o SHA-256, que é um algoritmo de criptografia que usa uma chave secreta para gerar a assinatura de um conteúdo.

**[01:55]** Passamos uma chave secreta em um conteúdo, então um novo conteúdo é gerado, como aconteceu com a assinatura da última aula. Este padrão é mais utilizado para situações mais simples. Exemplo, você tem um back-end que autentica o seu front-end. O back-end domina a geração de novos tokens. Não há terceiros se comunicando com ele. A chave secreta não pode ser compartilhada com ninguém, porque a parte dela se gera novos tokens. Já o RS-256, que significa RSA Signature with SHA-256, é um algoritmo de criptografia assimétrico, que usa uma chave pública e uma chave privada para gerar assinatura. A chave pública é distribuída para todos, e a chave privada é mantida em segredo somente por quem emite os tokens.

**[02:46]** Quem emite tem essa chave privada. Quem quiser validar, além do próprio servidor, tem a chave pública. Com a chave pública, só conseguimos verificar se o token foi assinado pela chave privada, não conseguimos gerar novos tokens. Este padrão é amplamente utilizado numa comunicação mais complexa e diversa entre várias aplicações que usam o mesmo token. Essas aplicações, até mesmo de terceiros, podem validar a autenticidade do JWT, além, claro, de extrair as informações do token. Existem os casos sem assinatura, então o valor para o algo seria none. Assim, o token seria composto apenas de duas partes, cabeçalho e payload. Nós vamos ver isso mais à frente. Já o TIP é o tipo do token, que é JWT por padrão. Isso informa que o token segue os padrões básicos do padrão JWT.

**[03:41]** Existem outros valores possíveis, como ROSE, JWE e etc. Outros valores são para situações mais específicas, por exemplo, se na verdade o payload do token não é aquele JSON totalmente aberto, ele está criptografado. Então o TIP seria JWE, JSON Web Encryption. Aí teríamos o acréscimo de mais uma propriedade, que é o WANK, para informar o algoritmo de criptografia para conseguirmos descriptografar as informações que estão no payload.

---

← [Estrutura do JWT](../m03-anatomia-jwt/f428-m03-a03-estrutura-do-jwt.md) · [Payload](../m03-anatomia-jwt/f428-m03-a05-payload.md) →
