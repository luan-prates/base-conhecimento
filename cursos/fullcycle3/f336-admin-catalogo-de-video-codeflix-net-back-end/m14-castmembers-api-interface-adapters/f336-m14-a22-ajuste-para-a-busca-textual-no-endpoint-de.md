---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "CastMembers API - Interface Adapters"
aula: 22
titulo: "Ajuste para a busca textual no endpoint de listagem"
duracao: "03:01"
status: transcrita
conteudo_id: 9176
video_id: "cc5978c1-3025-424f-90ff-8057a83c4286"
temas: []
---

# Ajuste para a busca textual no endpoint de listagem

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [CastMembers API - Interface Adapters](f336-m14-castmembers-api-interface-adapters.md)

← [Teste da busca textual no endpoint de listagem](../m14-castmembers-api-interface-adapters/f336-m14-a21-teste-da-busca-textual-no-endpoint-de-listagem.md) · [Teste da ordenação no endpoint de listagem](../m14-castmembers-api-interface-adapters/f336-m14-a23-teste-da-ordenacao-no-endpoint-de-listagem.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal! Seja muito bem-vindo, muito bem-vindo a mais uma aula. E vamos lá, então, ajustar o nosso endpoint para que ele realmente passe, né? Passe nesse teste aqui, tá quebrando, que é o teste da busca textual. Vamos lá. Nossos Controllers aqui, CacheMembersController. Ok, então vai ser a mesma coisa aqui, a gente já tem o Page e o PerPage, a gente aumenta o Search aqui também. Então vai ser o FromCarrie, né? Vai vim da CarrieString, FromCarrie. E Search, Search. Opa! Search. É uma String. E pode ser uma mentira, né? Então, opa! Era para ser uma interrogação aqui, ficou muito louco. Aí, beleza. Vixe! Nossa, acho que eu fiz algo bem errado aqui. Beleza, é uma String que pode ser Nullável, né?

**[00:48]** Ignorável. Search. E é isso que a gente precisa. Então aqui, o que eu faço? Eu vou verificar. Se é Null ou se é vazia, né? Se é vazia também não precisa fazer nada. Mas... Enfim, eu posso fazer só... Porque se for vazia vai passar vazio, já é vazio mesmo. Então, if Search is not Null. Input Search. Igual a Page, né? Na verdade, Search. SearchValue. Ah é, o Search não precisa do Value. Beleza. Se não for Null, passa o Search. Vamos ver agora se isso aqui já vai ser suficiente para o nosso teste rodar bonitinho.

**[01:36]** Vamos lá. Passou, passou, passou. Beleza. Tudo passando aí no nosso teste. Agora a gente roda todo mundo junto aqui, só para garantir. Se o List aí está ok. E aí a gente vê. Se está tudo certinho, aí é só a gente partir. Vamos lá. E aí a gente vê.

**[02:22]** Se está tudo certinho, aí é só a gente partir para o nosso próximo teste, que vai ser a busca ordenada. Aquela um pouquinho desafiadora, mas nem tão desafiadora agora, porque a gente já tem a base do teste de integração. A gente vai fazer a mesma coisa. A gente vai lá na base, vai pegar aquilo que a gente fez lá, vai replicar aqui e vai usar o teste que a gente fez antes para atestar que está tudo ocorrendo normalmente. Bom, perfeito. Deu certinho aí então. O nosso ListCastMembers.it passou todos os regimentos ali tranquilinho. Então, perfeito. A gente já fechou aí também a parte da busca textual. Na próxima aula a gente parte para a ordenação, beleza? Obrigado pela presença e até a próxima aula. Valeu.

---

← [Teste da busca textual no endpoint de listagem](../m14-castmembers-api-interface-adapters/f336-m14-a21-teste-da-busca-textual-no-endpoint-de-listagem.md) · [Teste da ordenação no endpoint de listagem](../m14-castmembers-api-interface-adapters/f336-m14-a23-teste-da-ordenacao-no-endpoint-de-listagem.md) →
