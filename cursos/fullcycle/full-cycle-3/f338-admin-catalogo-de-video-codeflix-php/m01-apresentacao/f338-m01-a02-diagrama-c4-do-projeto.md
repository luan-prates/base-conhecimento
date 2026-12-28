---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Apresentação"
aula: 2
titulo: "Diagrama c4 do projeto"
duracao: "03:41"
status: transcrita
conteudo_id: 7499
video_id: "097c0690-d14f-4b91-8032-328ed1987e8e"
temas: []
---

# Diagrama c4 do projeto

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Apresentação](f338-m01-apresentacao.md)

← [Boas-vindas ao módulo](../m01-apresentacao/f338-m01-a01-boas-vindas-ao-modulo.md) · [Mais detalhes do microservice catalogo de vídeos](../m01-apresentacao/f338-m01-a03-mais-detalhes-do-microservice-catalogo-de-videos.md) →

## Transcrição

**[00:00]** O que a gente vai fazer agora? Vou mostrar pra você exatamente uma visão geral, uma visão macro de todo o projeto CodeFlix. Exatamente pra você ter ideia de tudo que engloba nele. Então vamos lá. Então aqui o que a gente tem? Nós temos aqui os atores. E esses atores aqui desempenham alguns papéis dentro do sistema. Vou começar por esse ator aqui. Ele é justamente o assinante da plataforma, que é o usuário ali que vai assinar. Esse carinha daqui, o que ele basicamente faz? Ele vai fazer a assinatura. Então veja que a gente tem aqui um microserviço de assinatura. E esse microserviço de assinatura, ele vai se autenticar no QCloak. Esse é um ponto bem importante, essa autenticação, pra validar se um microserviço é realmente válido. E tem esse processo também de autenticação com o QCloak.

**[00:46]** Ele é bem inteligente, porque ele evita a dupla latência. Porque como ele gera uma chave de uma public key e uma private key, então através dessas chaves que ele vai trabalhar aqui, você consegue evitar essa dupla latência. Ele já consegue validar esse ator de uma vez só. Então isso vai ser bem interessante, a gente vai ver ao longo desses cursos aqui. Beleza. Ele também vai acessar aqui um front-end, que é um front-end de catálogo de vídeos. E esse front-end aqui, ele basicamente acessa os vídeos e tudo mais da CodeFlix. E esse front-end, ele consome de uma API, que é uma API de catálogo de vídeos. Vai disponibilizar os endpoints e tudo mais. Está bem descrito aqui também. Então veja a comunicação entre eles. E esse usuário aqui também, como ele precisa de autenticação, ele vai se autenticar no QCloak.

**[01:33]** Então todo o processo de autenticação e autorização está dentro do QCloak. Então ele vai liberar os papéis. Então, por exemplo, a gente tem esse ator aqui. Ele vai ter acesso apenas a esses dois microserviços. Então o QCloak é que vai validar esses acessos, vai validar essas permissões dele. Esse próximo ator aqui, ele é justamente o administrador do assinante. Então basicamente ele vai administrar o assinante. Esse carinha daqui. E ele também vai administrar os planos. Então veja que ele tem aqui um microserviço para fazer isso. Onde ele gerencia aqui os planos e as assinaturas. Também todo o microserviço que ele autentica no QCloak. Ponto bem importante. Sempre lembrando que o plano autêntico é o próprio QCloak Vita. Através dessa tóxica de chaves públicas e privadas.

**[02:20]** E nós temos ali também o administrador do catálogo de vídeos. Ele basicamente tem acesso a um front-end ali, que é um front-end em React. E esse carinha daqui é um SPA, como eu disse no React. E também autêntico aqui no QCloak. Então todo o nosso processo de autenticação é no QCloak. E esse carinha daqui, ele vai consumir esse back-end do admin de catálogo de vídeos. Que é justamente o projeto que nós vamos trabalhar neste módulo do curso. Então aqui a gente vai focar neste back-end. Inclusive na próxima aula eu vou dar um zoom maior neste cara aqui. Para mostrar mais detalhes dele. Então a gente vai trabalhar nele. E toda vez que, por exemplo, o administrador do vídeo aqui. Fazer o upload de um novo vídeo. E mandar aqui para o nosso back-end de vídeos. Então o que a gente vai fazer?

**[03:05]** Vamos mandar isso para um outro microserviço. Que é um microserviço feito em Go. E ele vai fazer o encoder desse vídeo. Então basicamente a gente pega o vídeo bruto em MP4. Manda para o encoder. Ele processa isso, devolve isso para a gente. E esse vídeo vai estar disponibilizado, vai estar disponível. Para depois funcionar no player de vídeo. Mas basicamente este é o processo que eu vou explicar com detalhes depois. Mas este aqui é o panorama geral do CodeFlix. Basicamente veja que ele é um projeto inspirado no próprio projeto do Netflix. E o panorama geral é isso. Então este é o diagrama C4 do nosso CodeFlix. É isso aí e até lá.

---

← [Boas-vindas ao módulo](../m01-apresentacao/f338-m01-a01-boas-vindas-ao-modulo.md) · [Mais detalhes do microservice catalogo de vídeos](../m01-apresentacao/f338-m01-a03-mais-detalhes-do-microservice-catalogo-de-videos.md) →
