---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Infra CastMembers"
aula: 15
titulo: "Implementando a paginação"
duracao: "03:35"
status: transcrita
conteudo_id: 8962
video_id: "728ca1bf-6f22-4fa6-8759-83e3dc6b9a97"
temas: []
---

# Implementando a paginação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Infra CastMembers](f336-m13-infra-castmembers.md)

← [Teste com paginação](../m13-infra-castmembers/f336-m13-a14-teste-com-paginacao.md) · [Teste de busca textual](../m13-infra-castmembers/f336-m13-a16-teste-de-busca-textual.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. Nessa aula a gente vai dar prosseguimento aí, né, e vai implementar de fato a nossa paginação no Cache Member Repository, ok? Então vamos lá, o teste não está passando, né, de fato. Vamos lá no nosso repositório, aqui nos repositórios. Nosso Cache Member Repository, ok? E aqui a gente tem a Couch Search, né, e agora a gente precisa implementar a paginação. Mas implementar a paginação vai ser bem tranquilo, o que a gente precisa fazer? Primeiro a gente precisa verificar quantos itens a gente tem que pegar, né. Então, na verdade, quantos itens a gente tem que pular. Eu vou colocar aqui var, né, toSkip, que vai ser, opa, toSkip, na verdade. ToSkip vai ser, na verdade, o nosso input.page, né, menos um.

**[00:49]** Input.page, menos um, vezes o nosso input.perPage, né. Ou seja, se eu estiver na página um, não vai pular nenhum. Se eu estiver na página dois, né, ele vai, vai dar menos um, e vai dar uma vez só pular a quantidade perPage. Ou seja, se eu coloquei cinco por página, ele vai pular cinco e começar no próximo, né. Então, a gente já tem a quantidade toSkip aqui. Então, vendo nesses itens aqui, eu tenho mais noTracking. Então, agora eu vou ter outro carinha aqui. Um vai ser o skip, skip, e aí eu vou pular o tanto que eu coloquei toSkip, opa, toSkip mesmo. Eu fecho esse cara, e aí eu vou dar um take. Se eu pegar, take, que é o tanto por página que eu preciso, ok.

**[01:39]** E aí eu dou um toListAiting. Em tese agora, aquele nosso teste aqui vai passar. Vamos ver. Venho aqui. Opa, na verdade, pô, deu um do delete aqui, mas tudo bem. Vamos só esperar ele terminar de rodar. Ok, então vamos rodar agora, né, de fato, de paginação. Ver se está tudo certinho, se ele vai paginar bonitinho. Opa, deu algum problema, vamos ver. Vamos ver lá.

**[02:26]** É o searchResultTotal. Ah, verdade, verdade, verdade. Nosso total aqui. Cadê o total? ItemsCount, a gente está pegando o total de itens, mas não pode ser mais. A gente vai ter que criar um novo carinha aqui chamado count. var count, que vai ser igual, né, aí a gente pode até contar o número de itens que a gente tem. Por enquanto, já vai ser o suficiente. Se eu fizer isso aqui. asNoTracking.count, ok. Então, por enquanto, é isso aqui para passar nesse teste, o nosso count aqui. Eu venho aqui no ItemsCount, porque ele vai mudar a cada vez. Eu coloco assim, para sempre pegar o total de tudo, ok? Então eu venho aqui no nosso teste Explora. Rodo aqui.

**[03:12]** Como eu não estou filtrando nada, ele vai trazer o total de tudo e vai acabar batendo com o total que eu espero. Beleza, tudo passou. Nas próximas aulas a gente vai entrar em alguns outros tipos de filtros, que aí esse total vai mudar de acordo com o filtro que a gente passar. E aí a gente trabalha um pouquinho melhor nele. Beleza, mas por enquanto, para o teste passar, aqui está show. Beleza? Bom, então, nessa aula aqui era isso. Muito obrigado e até a próxima aula. Valeu, hein!

---

← [Teste com paginação](../m13-infra-castmembers/f336-m13-a14-teste-com-paginacao.md) · [Teste de busca textual](../m13-infra-castmembers/f336-m13-a16-teste-de-busca-textual.md) →
