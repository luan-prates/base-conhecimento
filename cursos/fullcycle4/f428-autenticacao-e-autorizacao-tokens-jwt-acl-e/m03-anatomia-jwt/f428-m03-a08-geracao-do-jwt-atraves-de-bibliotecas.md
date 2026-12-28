---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "Anatomia JWT"
aula: 8
titulo: "Geração do JWT através de bibliotecas"
duracao: "01:58"
status: transcrita
conteudo_id: 15631
video_id: "4cfb0304-69fd-4017-b45d-eb5f22284978"
temas: []
---

# Geração do JWT através de bibliotecas

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [Anatomia JWT](f428-m03-anatomia-jwt.md)

← [Signature](../m03-anatomia-jwt/f428-m03-a07-signature.md) · [Configuração de ambiente e projeto do curso](../m04-jwt-no-backend/f428-m04-a01-configuracao-de-ambiente-e-projeto-do-curso.md) →

## Transcrição

**[00:00]** Vamos falar um pouco sobre a geração de tokens JWT através de bibliotecas. A geração de tokens JWT envolve o procedimento que já vimos aqui no curso. Temos que definir o header e o payload, codificá-los em base64 URL e gerar assinatura, além de depois validar o token. Apesar disso ser compatível com qualquer linguagem de programação, existem muitos detalhes que podem ser esquecidos ou boas práticas e recomendações que podem ser ignoradas. Tudo isso torna o JWT vulnerável a ataques. Por isso, não é recomendado gerar tokens JWT manualmente, a não ser que você tenha conhecimento profundo sobre o padrão JWT e sobre segurança da informação.

**[00:46]** A melhor prática é usar bibliotecas oficiais que já implementam o padrão JWT, que já seguem as boas práticas de segurança. Na página do JWT.io, podemos ver várias bibliotecas oficiais para várias linguagens de programação, como Node.js, Java, Python, Ruby. Essas bibliotecas já implementam o padrão JWT e já seguem as boas práticas de segurança, como a validação do token, a verificação da assinatura, a verificação do tempo de expiração e etc. Podemos ver também que em cada lib tem os algoritmos de criptografia suportados e até quais verificações adicionais são feitas. Essas verificações adicionais tornam o token mais seguro.

**[01:34]** Às vezes você está usando uma lib de autenticação no seu framework que não está presente aqui, mas por debaixo dos panos ela usa alguma coisa para lidar com o JWT. Verifique se essa LIB por debaixo dos panos é alguma dessas LIBs aqui, então você terá mais confiança e segurança na administração dos seus tokens JWT.

---

← [Signature](../m03-anatomia-jwt/f428-m03-a07-signature.md) · [Configuração de ambiente e projeto do curso](../m04-jwt-no-backend/f428-m04-a01-configuracao-de-ambiente-e-projeto-do-curso.md) →
