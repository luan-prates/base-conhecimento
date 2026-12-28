---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "JWT em clientes frontend"
aula: 1
titulo: "Overview de aplicação front-end"
duracao: "03:32"
status: transcrita
conteudo_id: 15731
video_id: "fa6bea7a-e839-44b3-8593-30f2c2bc3305"
temas: []
---

# Overview de aplicação front-end

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [JWT em clientes frontend](f428-m06-jwt-em-clientes-frontend.md)

← [Sessão stateless](../m05-jwt-em-clientes-backend/f428-m05-a07-sessao-stateless.md) · [Overview da aplicação Single Page Application](../m06-jwt-em-clientes-frontend/f428-m06-a02-overview-da-aplicacao-single-page-application.md) →

## Transcrição

**[00:00]** O último tipo de client que nós vamos ver é um client que está rodando apenas no browser. Então nós podemos falar exatamente que aqui é um JS. Muita gente gosta, muita gente não gosta, nós estamos trabalhando exatamente com esse camaradinha aqui no curso. Então eu tenho aí uma aplicação qualquer construída com Vanilla.js, com React, com Angular, com Vue, com Svelte, enfim, tem para tudo que é gosto hoje em dia. Esse tipo de aplicação, ela vai ter lá a tela dela toda construída direto no browser, não tem servidor nenhum, toda a comunicação vai acontecer com outras APIs. Então, ela vai ter que fazer o envio das credenciais lá para a nossa API, ela vai retornar os tokens, aí o ponto é onde nós vamos armazenar essas informações. A escolha desse armazenamento e as vantagens e desvantagens, nós temos que saber para, de fato, escolher o melhor lugar, dado os riscos que cada um vai ter.

**[01:09]** Então, nós temos aqui três lugares. A princípio, que o browser tem outros tipos de armazenamento, mas os três mais convencionais seriam cookie, local storage ou session storage. Todos esses armazenamentos vão ter vantagens e desvantagens, vão ter riscos, vão ter possibilidades a ataques. E a gente precisa conhecê-los, saber as vulnerabilidades para saber como se proteger. Mas, independente também de como a gente fizer o armazenamento, depois qualquer coisa que a gente precisa consultar lá na nossa API, API de vendas ou qualquer coisa assim, pode ser até um outro projeto, pode ser a própria API aqui que ela tem, um outro core business.

**[01:55]** Então, preciso passar uma request com a autenticação. E também nós vamos falar sobre modos diferentes. No momento, a gente aceita um authorization header, mas nós podemos passar de outras formas também. Mas o ponto é que agora no browser nós estamos muito mais suscetíveis a ataques de vários tipos. Nós não vamos nos concentrar nesses ataques agora, mas a gente já vai falar de várias coisas durante essas próximas aulas mas logo de cara isso aqui já serve uma reflexão eu imagino que muitos de vocês já devam lidar com aplicações desse tipo com APIs que estão retornando ao JWT e talvez você já esteja ciente de qual lugar está sendo armazenado, aí você está pensando agora se você deve rever se está certo, se está errado, e na verdade todos esses lugares aqui não tem erro ou acerto.

**[02:57]** Você está armazenando e você está disposto a passar por esses riscos aqui. Algumas formas vão fazer com que fique mais fácil lidar com o Manuseio do Stoking, outras não. Quanto mais restritivo, mais segurança. Quanto mais flexível, menos seguro. Isso é uma regra de forma geral. Para você poder ter segurança, você tem que ter mais burocracia. Para você poder ter mais flexibilidade, você perde um pouco de segurança. Então, vamos implementar isso no front-end.

---

← [Sessão stateless](../m05-jwt-em-clientes-backend/f428-m05-a07-sessao-stateless.md) · [Overview da aplicação Single Page Application](../m06-jwt-em-clientes-frontend/f428-m06-a02-overview-da-aplicacao-single-page-application.md) →
