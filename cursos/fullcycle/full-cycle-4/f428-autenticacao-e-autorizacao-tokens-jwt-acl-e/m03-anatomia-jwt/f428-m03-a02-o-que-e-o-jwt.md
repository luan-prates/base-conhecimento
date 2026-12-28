---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "Anatomia JWT"
aula: 2
titulo: "O que e o JWT"
duracao: "02:55"
status: transcrita
conteudo_id: 15626
video_id: "ae108fd5-aa59-4ef9-87af-e7f370b77ab9"
temas: []
---

# O que e o JWT

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [Anatomia JWT](f428-m03-anatomia-jwt.md)

← [Historia do JWT](../m03-anatomia-jwt/f428-m03-a01-historia-do-jwt.md) · [Estrutura do JWT](../m03-anatomia-jwt/f428-m03-a03-estrutura-do-jwt.md) →

## Transcrição

**[00:00]** O JWT é um padrão de tokens que usa o formato JSON para transmitir informações entre sistemas de forma segura e compacta. O JSON é composto por três partes, o cabeçalho ou o header, as reivindicações ou climbs, mas também podemos chamar de payload, e a assinatura ou signature. Assinatura ou Signature. Ele faz parte da especificação RFC 7519 da IETF e define um formato compacto, autocontido e transparente para as informações. Diferente dos tokens opacos, temos todas as informações do token no próprio token, além de conseguir armazenar outras informações não sensíveis como o nome, e-mail e permissões do usuário.

**[00:49]** Na verdade, JWT faz parte da família do José, ou José, não tem problema como você quer pronunciar, que é a sigla para JSON Object Sign and Encryption, que inclui todos os padrões para trabalhar com tokens usando JSON, como o JWE, JSON Web Encryption, JWS, JSON Web Signature, JWA, JSON Web Algorithms, JWK, JSON Web Key, JWKS, JSON Web Key Set, etc. Cada um desses é uma especificação na IETF. Vamos falar agora sobre as partes do token JWT.

**[01:44]** O cabeçalho ou header é a primeira parte do token e contém o tipo do token e o algoritmo de criptografia usado para assinar esse token. O cabeçalho é codificado em Base64 e é a menor parte do token. As reivindicações ou clients, mas também podemos chamar de payload, é a segunda parte do token e contém as informações do token, como o nome do usuário, e-mail, as permissões. As reivindicações são codificadas também em B664 e são a maior parte do token. A assinatura ou signature é a terceira parte do token e contém a assinatura do token, que é gerada a partir do cabeçalho, das reivindicações ou payload e de uma chave secreta. A assinatura é usada para verificar se o token foi alterado durante a transmissão.

**[02:36]** O JWT é muito seguro, porque a assinatura garante que o token não foi alterado durante a transmissão, além de permitir que o servidor verifique se o token é válido, sem necessidade de um storage ou banco de dados. Vamos aprofundar nesse padrão durante as próximas aulas.

---

← [Historia do JWT](../m03-anatomia-jwt/f428-m03-a01-historia-do-jwt.md) · [Estrutura do JWT](../m03-anatomia-jwt/f428-m03-a03-estrutura-do-jwt.md) →
