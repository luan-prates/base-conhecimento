---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Introdução"
aula: 2
titulo: "Recapitulando a Solução"
duracao: "02:51"
status: transcrita
conteudo_id: 7566
video_id: "f78570f2-2819-44f2-854f-9e7678eda953"
temas: []
---

# Recapitulando a Solução

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Introdução](f336-m01-introducao.md)

← [Introdução](../m01-introducao/f336-m01-a01-introducao.md) · [Recapitulando o Microsserviço](../m01-introducao/f336-m01-a03-recapitulando-o-microsservico.md) →

## Transcrição

**[00:00]** Opa, fala pessoal, e aí, beleza? Bom, vocês já tiveram uma aula onde foi passado em detalhes esse C4 aqui, todo o fluxo do CodeFlix, porém, eu vou fazer uma apanhada geral somente para você dar uma recapitulada, para você estar novamente ali na mesma página do que a gente vai falar aqui sobre todo o CodeFlix, sobre os sistemas ali, sobre os atores. Então, é isso que a gente vai falar nesta aula. Na próxima aula, a gente vai entrar a fundo no catálogo de vídeos de fato, no IPA, de Administração do Catálogo de Vídeo, que é o mesmo serviço que a gente vai trabalhar neste módulo. Beleza? Bom, vamos ver aqui. A gente vai ter, de maneira geral, no CodeFlix como um todo, teremos três atores. Um dos atores é o administrador do catálogo de vídeo.

**[00:45]** Aqui é o usuário que vai utilizar o front-end, que vai consumir a IPA que a gente está fazendo aqui neste módulo. O administrador do catálogo de vídeo vai utilizar o front-end, que vai ser o módulo ingênito que a gente vai fazer ele. Na verdade, vai ser com outro tutor, com o BlitzCard, que vai ser sensacional, vai agregar bastante também. E, bom, este aqui vai ser a IPA que vai consumir o back-end que estamos fazendo, o microserviço de administração do catálogo de vídeo que a gente está fazendo de fato. E aqui no nosso microserviço, a gente vai também conversar, conversar de maneira assíncrona, através de mensageiro e eventos, com o encoder de vídeos. O encoder de vídeos, assim que a gente cadastra um vídeo, ele vai encodar, vai tratar o encoding do vídeo, tratar essa questão aí para a gente e retornar para o Advent Catálogo de Vídeos.

**[01:35]** A gente vai utilizar o Kafka Connect também para a gente estar passando esses dados do... Ah, um vídeo novo cadastrado, um membro de evento, um vídeo editado e etc. A gente vai estar mandando para o Kafka Connect. E o catálogo de vídeos é a IPA que vai fornecer para o nosso front-end de catálogo de vídeos. Esse front-end de catálogo de vídeos é a carinha da Codefix. A hora que o usuário entra, o usuário assinante, o usuário que pagou para estar vendo os vídeos, a hora que ele entrar, essa é o front-end que ele vai ver, essa é a carinha que ele vai ver, este front-end aqui, que vai conseguir os dados da IPA de catálogo e, por sua vez, vai receber os dados através do Kafka Connect do microserviço que a gente está fazendo. Beleza? E temos aí também o microserviço de assinatura, que vai ser o microserviço onde vai gerenciar as assinaturas, os assinantes e etc.

**[02:20]** E esse cara vai conversar com o Key Cloak. Key Cloak é o nosso serviço de identidade do usuário, é o nosso CDP, é o nosso serviço de gestão dos usuários. Ele realiza a autenticação, a gestão dos usuários de maneira geral. E, bom, fazendo um apanhado geral, é isso que a gente, é todo esse parque aí de microserviços e todo esse sistema, essa é a nossa solução. E, poxa, vai ser sensacional. E, bom, vamos juntos aí, beleza? Bom, abração e até a próxima aula.

---

← [Introdução](../m01-introducao/f336-m01-a01-introducao.md) · [Recapitulando o Microsserviço](../m01-introducao/f336-m01-a03-recapitulando-o-microsservico.md) →
