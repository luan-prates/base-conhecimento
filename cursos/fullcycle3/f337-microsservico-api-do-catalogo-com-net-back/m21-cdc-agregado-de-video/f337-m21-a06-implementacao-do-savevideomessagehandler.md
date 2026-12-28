---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "CDC - Agregado de Vídeo"
aula: 6
titulo: "Implementação do SaveVideoMessageHandler"
duracao: "02:16"
status: transcrita
conteudo_id: 12860
video_id: "7c3058e8-95ba-4e3a-a6a6-535e79be9a14"
temas: []
---

# Implementação do SaveVideoMessageHandler

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [CDC - Agregado de Vídeo](f337-m21-cdc-agregado-de-video.md)

← [Implementação do método GetVideo no CatalogClient](../m21-cdc-agregado-de-video/f337-m21-a05-implementacao-do-metodo-getvideo-no-catalogclient.md) · [Autenticação](../m22-conteudo-adicional/f337-m22-a01-autenticacao.md) →

## Transcrição

**[00:00]** Olá! Seja muito bem-vindo a mais uma aula aqui do nosso curso. E na aula de hoje nós iremos criar um Message Render Save Video. Então vamos lá. Eu estou com o projeto infra.message aberto. Aqui dentro de Consumers, Message Renders, nós adicionaremos uma nova pasta, um novo diretório, que será o diretório Video. Beleza! E aqui dentro nós teremos o arquivo SaveVideoMessageRender, que será uma classe. E nós podemos utilizar aqui a mesma lógica que nós utilizamos, por exemplo, para gênero. Nós precisamos implementar aqui iMessageRender de T, onde T, no nosso caso, vai ser um Video Payload Model. Nós vamos utilizar o Mediator. Aqui nós precisamos obter o ID da nossa mensagem, o ID do vídeo. Para o caso de vídeo, nós não precisamos desse before. Nós sabemos que nós sempre receberemos o ID no after. Por quê? Esse before nós colocamos aqui para nós conseguirmos atender aos casos em que nós recebemos eventos de delete, naquelas tabelas de associações. Nas tabelas, por exemplo, de gêneros e catégores. Como eu já expliquei, nós não faremos isso para vídeo. Nós estaremos ouvindo simplesmente aos eventos de read, create, update da tabela de vídeos. E nós sempre teremos aqui o ID na propriedade after. Beleza! Mas vamos copiar aqui toda essa implementação e alterar aquilo que nós precisamos alterar. Então, vou ajustar aqui. Beleza! MessageRender é o que nós precisamos de um Video Payload Model.

**[01:30]** Vamos importar todos os nossos usings. Nós não vamos precisar desse SaveDM aqui. Vamos alterar o nome do consultor. Aqui, como eu acabei de dizer, nós vamos utilizar o after. Não precisamos desse propagador aqui de novo. Vamos deixar aqui sem esse operador. Beleza! E aqui, nós vamos utilizar SaveVideoInput com esse ID. E pronto! Basta nós enviarmos o nosso input para o mediator e qualquer exceção será tratada ali pelo nosso consumer base. Beleza! Dessa forma, nós já finalizamos o nosso SaveVideoMessageRender. Na próxima aula, trabalharemos no DeleteVideoMessageRender. Espero que você tenha gostado. Vejo você na nossa próxima aula!

---

← [Implementação do método GetVideo no CatalogClient](../m21-cdc-agregado-de-video/f337-m21-a05-implementacao-do-metodo-getvideo-no-catalogclient.md) · [Autenticação](../m22-conteudo-adicional/f337-m22-a01-autenticacao.md) →
