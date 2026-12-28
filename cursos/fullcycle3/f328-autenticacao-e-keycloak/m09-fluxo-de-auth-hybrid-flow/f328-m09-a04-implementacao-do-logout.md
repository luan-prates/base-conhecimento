---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Autenticação e Keycloak"
modulo: "Fluxo de auth - Hybrid Flow"
aula: 4
titulo: "Implementação do logout"
duracao: "02:38"
status: transcrita
conteudo_id: 11026
video_id: "dcbb9f2c-7fa2-46fe-9d46-c527adcb20bd"
temas: []
---

# Implementação do logout

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Autenticação e Keycloak](../f328-autenticacao-e-keycloak.md) › [Fluxo de auth - Hybrid Flow](f328-m09-fluxo-de-auth-hybrid-flow.md)

← [Trocando code pelo access e refresh token](../m09-fluxo-de-auth-hybrid-flow/f328-m09-a03-trocando-code-pelo-access-e-refresh-token.md) · [Teoria do Resource Owner Password Credentials](../m10-fluxo-de-auth-resource-owner-password/f328-m10-a01-teoria-do-resource-owner-password-credentials.md) →

## Transcrição

**[00:00]** Salve dez, beleza? Continuamos essa saga aqui no Kikloke. Para fechar o Hybrid Flow, nós vamos fazer o logout e não tem que fazer modificação nenhuma, mas a gente já tinha feito, na verdade, tem que fazer sim, que é destruir o Refresh Token que está armazenado nos cookies. Eu não sei se eu respondi essa pergunta no Implicit Flow, que a gente não tem acesso ao Refresh Token. Lá, para a gente poder fazer uma renovação, forçaria-se bater no Kikloke e voltar. Se eu quero um ambiente independente que ele possa se renovar, aí eu uso o Hybrid Flow.

**[00:48]** Se você puder, use a Authorization Code, porque vai ser o mais seguro e daqui a pouco nós vamos ver a forma definitiva que é recomendada para front-ends, a forma mais segura de trabalhar com essa autenticação em front-ends e também em outro tipo de aplicação, pode ser mobile, pode ser desktop, mas não vamos falar disso nessa aula. Então, a gente tem que remover também o Refresh Token. Vamos... fazer aqui o logout, bem simples, ele vai redirecionar. Olha o que vai acontecer, ele pegou o histórico todo aqui, aí vamos ver o que é o logout, aí ele vai redirecionar lá com o ID Token Hint.

**[01:37]** Passando... Tudo bonitinho, então ele vai fazer o redirect para login e login faz a volta para o Kikloke novamente, passando as informações ali. Deixa eu de bola, aí a gente se autentifica aqui de novo. Se eu quiser voltar com a minha autenticação, beleza. Então, estou autenticado, inclusive tem um console.log aqui que acho que eu deixei de lixo. Eu tinha até acrescentado esse aqui, pode deixar um console.error caso ele dê um velho token. Foi assim que eu acabei descobrindo o erro que aconteceu na aula anterior. Então, mais uma vez, a gente tem aqui mais um fluxo com a imagem, com o plant.uml e também aqui com a explicação, se ele tem single sign-on ou não, como se trabalha com ele.

**[02:31]** Então, fica mais esse material aí para vocês, pessoal. Vamos seguir na nossa saga, é isso aí e até a próxima.

---

← [Trocando code pelo access e refresh token](../m09-fluxo-de-auth-hybrid-flow/f328-m09-a03-trocando-code-pelo-access-e-refresh-token.md) · [Teoria do Resource Owner Password Credentials](../m10-fluxo-de-auth-resource-owner-password/f328-m10-a01-teoria-do-resource-owner-password-credentials.md) →
