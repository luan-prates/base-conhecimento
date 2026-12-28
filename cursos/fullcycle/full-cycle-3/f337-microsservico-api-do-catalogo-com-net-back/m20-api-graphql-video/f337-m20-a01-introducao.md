---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Api GraphQL - Video"
aula: 1
titulo: "Introdução"
duracao: "01:23"
status: transcrita
conteudo_id: 12739
video_id: "1edf0f06-7249-4149-8f62-000557c8a194"
temas: []
---

# Introdução

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Api GraphQL - Video](f337-m20-api-graphql-video.md)

← [Implementação do SearchVideo](../m19-gateway-de-video/f337-m19-a08-implementacao-do-searchvideo.md) · [Definição do Schema](../m20-api-graphql-video/f337-m20-a02-definicao-do-schema.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso, e seja muito bem-vindo também a mais um dos nossos módulos. Nós iremos, neste módulo, atualizar a nossa API GraphQL, adicionando aqui um novo campo, que será o campo vídeos. Através deste campo, o usuário pode informar parâmetros de paginação, um termo para busca e parâmetros de ordenação, exatamente como nós temos para Cast Members, Categories e Genres. Então, nós não vamos mudar aqui, basicamente, nada. Nós teremos um Search Video Payload, exatamente como nós temos um Search Cast Member Payload, sendo retornado na nossa busca, onde nós teremos Cart Page, Per Page, Total e Items, porém, neste caso, com um novo Payload, um Payload que corresponde àquele Video Model Output que nós criamos para o nosso Use Case.

**[00:48]** Então, nós vamos seguir aqui o mesmo padrão. Nós teremos, simplesmente, uma informação adicional, teremos um conceito novo ao final do nosso módulo, que é o conceito de Custom Resolvers, onde nós veremos como nós conseguimos desenvolver uma abordagem de Lazy Loading para alguns campos que nem sempre estão acessados e que, às vezes, eles necessitam de Queries adicionais. Mas nós falaremos em detalhes sobre estes campos e sobre Custom Resolvers ao final deste módulo. Então, eu espero que você esteja animado e nós nos vemos na nossa próxima aula.

---

← [Implementação do SearchVideo](../m19-gateway-de-video/f337-m19-a08-implementacao-do-searchvideo.md) · [Definição do Schema](../m20-api-graphql-video/f337-m20-a02-definicao-do-schema.md) →
