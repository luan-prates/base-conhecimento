---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura do projeto prático - Codeflix"
modulo: "Visão geral"
aula: 9
titulo: "Autenticação"
duracao: "03:31"
status: transcrita
conteudo_id: 7613
video_id: "0d73c569-ee37-40df-8163-7cc7968fc246"
temas: []
---

# Autenticação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura do projeto prático - Codeflix](../f329-arquitetura-do-projeto-pratico-codeflix.md) › [Visão geral](f329-m01-visao-geral.md)

← [Resiliência e self healing](../m01-visao-geral/f329-m01-a08-resiliencia-e-self-healing.md) · [Microsserviços do sistema](../m01-visao-geral/f329-m01-a10-microsservicos-do-sistema.md) →

## Transcrição

**[00:00]** Agora, meu povo, o bicho vai pegar. A gente vai falar de um assunto que normalmente ele é realmente muito requisitado quando a gente está falando de microserviços, que é todo o nosso processo de autenticação. Como que eu posso tomar decisões para eu fazer a autenticação entre os meus microserviços? Já dá para perceber que se diversos microserviços precisam de autenticação, você vai ter que centralizar a sua autenticação em algum local. E é por conta disso que a gente vai utilizar um serviço de identidade open source, que ele é chamado de KeyCloak. O KeyCloak é um projeto absolutamente fantástico, existem alguns concorrentes no mercado, mas o KeyCloak é open source, ele é extremamente maduro, extremamente consolidado.

**[00:48]** Bom, o que acontece? Nesse nosso caso, para a gente trabalhar com autenticação, nós vamos trabalhar por padrão com o OpenID Connect. O OpenID Connect é uma camada acima do OAuth2, que vai nos ajudar a conseguir o processo de autenticação e conseguir pegar e disponibilizar para o usuário, ou para a aplicação, para a SPA dele, todas as informações que ele precisa para conseguir interagir com a nossa aplicação. Legal? Uma outra coisa interessante, que você vai ver que a gente vai precisar em nosso caso, é fazer com que o KeyCloak fique adaptável ao tema da nossa aplicação. E o porquê que eu estou dizendo isso? Porque não adianta a gente ter a nossa aplicação toda bonitinha, dark mode, etc, e quando cair no KeyCloak, aparece tudo feião ali.

**[01:40]** Então por conta disso, a gente vai customizar o tema e você vai ficar de queixo caído como que a gente vai fazer isso, utilizando ainda o Create React App para trabalhar com o React e fazer todo o nosso processo, toda a nossa parte de autenticação e o front-end da autenticação no KeyCloak integrado com o React. Legal? Uma outra coisa que você vai perceber, e a gente vai entrar mais a fundo nisso, é em relação a parte de compartilhamento da chave pública com os serviços para verificação de autenticidade dos tokens. Uma coisa que é muito evidente é que não dá para fazer com que todos os sistemas que precisem se autenticar, a cada requisição, ele bata no nosso KeyCloak para ver se aquele token é válido.

**[02:29]** E para isso, a gente vai receber, a gente vai pegar uma chave pública para a gente conseguir fazer a validação desse token. Então isso vai ser bem interessante. E você vai perceber também que a gente consegue trabalhar com a Access Control List, com a ACL, exatamente para conseguir separar o tipo de usuário, o que cada cara pode fazer e etc. Legal? E, obviamente, com esse processo, a gente vai rodar flows específicos do Altitude OpenID Connect para fazer com que uma SPA consiga falar com o back-end que está disponibilizando APIs, utilizando também o nosso KeyCloak. Bacana? Então é essa a pegada que a gente vai fazer e no próximo vídeo a gente vai começar a entender um pouquinho melhor a dinâmica de como a comunicação e a interação entre os nossos serviços funcionam.

**[03:27]** Bacana? Então um grande abraço e até o nosso próximo vídeo.

---

← [Resiliência e self healing](../m01-visao-geral/f329-m01-a08-resiliencia-e-self-healing.md) · [Microsserviços do sistema](../m01-visao-geral/f329-m01-a10-microsservicos-do-sistema.md) →
