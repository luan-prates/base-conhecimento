---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "Anatomia JWT"
aula: 7
titulo: "Signature"
duracao: "02:41"
status: transcrita
conteudo_id: 15630
video_id: "d36e32c3-659e-49cd-9b37-951502cb71ab"
temas: []
---

# Signature

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [Anatomia JWT](f428-m03-anatomia-jwt.md)

← [Tabela das registered claims](../m03-anatomia-jwt/f428-m03-a06-tabela-das-registered-claims.md) · [Geração do JWT através de bibliotecas](../m03-anatomia-jwt/f428-m03-a08-geracao-do-jwt-atraves-de-bibliotecas.md) →

## Transcrição

**[00:00]** Vamos falar um pouco sobre a assinatura do JWT, a terceira parte do token. A assinatura é usada para garantir que o token foi emitido por ele quem disser, e não foi alterado durante a transmissão. Imaginemos a assinatura como um carimbo de cartório, um reconhecimento de firma, que garante que o documento é autêntico e que não foi alterado. Aqui usamos as especificações JWS, JSON Web Signature, e o JWA, JSON Web Algorithms, para definir os algoritmos de criptografia e assinatura do token. Como já vimos, a assinatura do token pode ser feita através de vários algoritmos, como o HS256, ES256 e etc. A assinatura bate com as informações que estão no header, ou seja, se no header diz que é HS256, então a assinatura foi gerada com o algoritmo HS256.

**[00:53]** Se no header diz que é RS256, então a assinatura foi gerada com o algoritmo RS256. Independente da criptografia utilizada, a assinatura gerada sempre será o resultado da combinação do header mais o payload e uma chave secreta, que pode ser um certificado digital ou simplesmente uma sequência de caracteres. É a partir dela que conseguimos verificar se o token é válido ou não. A escolha do algoritmo de assinatura depende do contexto do seu sistema. Se você tem um sistema monolítico com front-end, um HS256 é suficiente. O sistema monolítico emitirá e validará o token. Se você tem um sistema distribuído com vários sistemas se comunicando e usando o mesmo token JWT, usar o HS256 será ineficiente porque todo sistema para verificar se o token é válido deverá fazer uma chamada HTTP para o emissor do token, e isso é um gargalo.

**[01:55]** Neste caso, o RS256 é melhor, porque teremos um certificado com chave privada que fica com o emissor do token e a chave pública que fica com os sistemas que querem validar o token. Todos os sistemas de forma independente podem validar o token sem precisar chamar o emissor do token, sem necessitar acessar esse sistema que está emitindo os tokens de JWT. Este padrão é mais utilizado por APIs gateGateways, Load Balancers e afins. Não vamos falar disso nesse curso, mas recomendo você estudar um pouco mais sobre isso. Mas de qualquer forma, quando você tem vários sistemas, o RS-256 será melhor.

---

← [Tabela das registered claims](../m03-anatomia-jwt/f428-m03-a06-tabela-das-registered-claims.md) · [Geração do JWT através de bibliotecas](../m03-anatomia-jwt/f428-m03-a08-geracao-do-jwt-atraves-de-bibliotecas.md) →
