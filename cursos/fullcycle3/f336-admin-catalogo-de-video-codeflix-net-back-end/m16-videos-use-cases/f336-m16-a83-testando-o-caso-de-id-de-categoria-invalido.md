---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 83
titulo: "Testando o caso de id de categoria inválido"
duracao: "03:41"
status: transcrita
conteudo_id: 10154
video_id: "7878e709-28a1-47ac-aca2-32e91612890d"
temas: []
---

# Testando o caso de id de categoria inválido

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Implementando o relacionamento com categorias no UpdateVideo](../m16-videos-use-cases/f336-m16-a82-implementando-o-relacionamento-com-categorias-no.md) · [Implementando o relacionamento com CastMember no UpdateVideo](../m16-videos-use-cases/f336-m16-a84-implementando-o-relacionamento-com-castmember-no.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Na taula aqui, a gente vai dar para o segmento, e a gente vai fazer o teste de quando passar um ID de categoria inválido, né? Aqui a gente já viu que o teste passou, a gente pega aqui, pode dar, está todo mundo passando aqui no Update Vídeo. Só deixar rodar aqui, vamos lá, todo mundo passando. Então, agora a gente vai ver quando eu passar um ID inválido ali para o Update Vídeo, né? Então, vamos lá, lá no Update Vídeo Teste, Update Vídeo Teste, ok. Vou criar um cara novo aqui, Update Vídeos with Genre IDs, Update Vídeos with Category IDs, ok. Mas ele é novo, ele vai estar aqui. Esse é Update Vídeo Trolls when Invalid Genre ID.

**[00:45]** A gente vai criar um exatamente igual, porém vai ser um Update Vídeo Trolls when Invalid Category ID. Category ID, opa, Category ID, ok, eu vou colocar o mesmo nome aqui em cima. Perfeito, o Exemplo Vídeo vai se manter. Esse Exemplo Genres IDs, a gente pode mudar para Exemplo IDs, acho até que eu tinha feito isso. Exemplo IDs, ok, Invalid Genre ID vai ser Invalid ID, Invalid ID, opa, Invalid ID, ok.

**[01:38]** Input Invalid IDs List, ok, beleza. Só que aqui, na verdade, o Input Invalid Lists vai ser para o Category. Aqui a gente coloca o Category IDs Response, que vai ser dele, esse cara. Invalid Repository, beleza, esse cara vai ter o ID, esse cara pode ser qualquer um. Ah, e aí vai rolar, eu espero que aqui ele me fale Category, né, Category na verdade, Category. Related Category ID ou IDs, né, não encontrados e me mande o Invalid aqui. Vamos ver se é isso que está acontecendo. Vou dar a galera toda de novo. Opa, quebrou, eu esperava ali um Exception, mas o que foi lançado foi um Null Reference Exception.

**[02:35]** Ah, verdade, o que eu coloquei aqui foi o Genre, na verdade é o Category Repository. Ok, e aqui também é um Category Repository. Bom, perfeito, tudo passando aqui então, tudo rodou bonitinho. Então, quando dá erro, realmente está dando um Exception e está vindo aqui, né, essa aula foi bem rápida, só para a gente fazer o mesmo teste aí de quando a gente passa um ID de categoria inválido, né.

**[03:26]** Na próxima aula a gente parte então para estar implementando aí nessa mesma validação, na verdade começando o teste ali de passar o Cache Member ID, né, relacionado a esse filme aí, esse vídeo. Beleza? Muito obrigado por estar comigo mais uma aula e até a próxima. Abração, valeu!

---

← [Implementando o relacionamento com categorias no UpdateVideo](../m16-videos-use-cases/f336-m16-a82-implementando-o-relacionamento-com-categorias-no.md) · [Implementando o relacionamento com CastMember no UpdateVideo](../m16-videos-use-cases/f336-m16-a84-implementando-o-relacionamento-com-castmember-no.md) →
