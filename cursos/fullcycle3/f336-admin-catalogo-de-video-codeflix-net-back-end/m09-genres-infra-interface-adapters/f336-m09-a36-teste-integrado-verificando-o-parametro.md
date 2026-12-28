---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres Infra - Interface Adapters"
aula: 36
titulo: "Teste integrado verificando o parâmetro CategoryIds opcional do input do UpdateGenre.mp4"
duracao: "06:59"
status: transcrita
conteudo_id: 8607
video_id: "11482325-e69e-4858-aa7e-87710732cb96"
temas: []
---

# Teste integrado verificando o parâmetro CategoryIds opcional do input do UpdateGenre.mp4

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres Infra - Interface Adapters](f336-m09-genres-infra-interface-adapters.md)

← [Teste integrado do UpdateGenre quando o genre não existe](../m09-genres-infra-interface-adapters/f336-m09-a35-teste-integrado-do-updategenre-quando-o-genre-nao.md) · [Teste integrado delete Genre](../m09-genres-infra-interface-adapters/f336-m09-a37-teste-integrado-delete-genre.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula, e o nosso último teste aí no nosso Update Genra, né? O que a gente vai fazer? A gente vai testar aquele... o nosso parâmetro aí do input, né? Na verdade, a nossa propriedade do input, que é o CategoryId, ele é opcional. Se eu não passo, é para não alterar os relacionamentos que aquele Genra tem com categorias. Se eu passo, aí é para alterar, né? A gente já fez um teste alterando, tá alterando, belezinha, mas agora a gente vai fazer um teste desse... dessa questão do opcional, e se eu passo em branco, beleza? Então, vamos lá! Isso aí a gente vai... vai ser como relacionamento, então eu posso pegar direto aqui o nosso... o nosso Update Genra with CategoriesRelations, com CategoriesRelations. Vamos lá! Update Genra without... without new CategoriesRelations, né? Sem novos relacionamentos com categorias.

**[00:58]** Vamos ver o que ele faz? Se eu venho aqui, na verdade, vou parar nesse cara aqui, né? E não passo nada. Então, aqui, eu também não preciso desse new, new RelatedCategories aqui, eu não preciso. Vamos ver o que que vai afetar aqui, para baixo. Na verdade, nada até aqui. Beleza, aqui também não. Acho que aqui nos Assets, né? Aqui ele vai reclamar que eu não tenho o new, porém aqui eu vou, então, manter o Related, que é o que eu tinha antes, RelatedCategories, ok. Onde eu estava com o new, eu já não preciso mais do new. Na verdade, era só aqui. Categories, ok. E onde eu estou testando esse restante? RelatedCategoriesIdsFromDB, ah, está no input, né? Tem alguns aqui que eu estou verificando no input, e não é para bater com o input, não.

**[01:46]** Na verdade, aqui também eu estou verificando com o input, né? Perfeito. Na verdade, perfeito não, né? Eu tenho que verificar, na verdade, esse cara tem que ser equivalente ao meu RelatedCategories, na verdade, RelatedCategories, RelatedCategories, isso. Então, eu preciso pegar os Ids do meu RelatedCategories, né? Então, eu vou pegar aqui, somente um ListGuide, Guide, opa, e esse carinha vai ser o meu ExpectedCategories, ExpectedRelatedCategories, na verdade, CategoriesIds. Vai ser o que? Vai ser o meu RelatedCategories, né?

**[02:37]** Ponto, eu dou um Select nesse cara, Select, e aqui eu tenho o Categories, Category, e na verdade eu vou pegar o CategoryId, Category.id, ok. E dou um ShowList nesse cara, ShowList. Belezinha. Então, eu vou vir aqui, só fazer isso aqui, beleza. Então, esse aqui é o meu ExpectedRelatedCategories. Então, o que eu espero aqui? RelatedCategoriesIdsFromOutput, eu espero que seja equivalente a esse cara aqui, na verdade. Que é o cara que eu já tinha antes de fazer o update, né? Vamos ver, aqui o Clio, aí o GeneralsFromDB, opa, beleza. Vou pegar aqui o RelatedCategoriesIdsFromDB, e eu quero que seja igual também ao meu Input. Ok. Bom, acho que é isso, então.

**[03:32]** Bom, o que está no banco tem que ser igual ao que estava inicial, sem alterar, e também o que veio do Output tem que ser igual ao que estava sem alterar também. E aqui aconteceu o count, né? Eu fiz um count aqui do nosso ShouldHaveCount, esse aqui eu nem fiz o ShouldHaveCount, mas bom, equivalente já vai bater tudo isso. Vamos ver se esse carinha vai passar? Aqui, opa, esqueci de alterar lá em cima, né? Vamos lá, without, without, ok. Beleza, bom, daqui a pouco ele altera aqui também, alterou. Vamos rodar, ver se ele está passando. Vamos ver se, poxa, eu não passando nenhum, opa, na verdade ali eu estava passando, né? Peguei errado. Eu não passando os Ids de categoria aqui, vamos ver se ele consegue manter certinho como estava já.

**[04:26]** Beleza, vamos ver. Bom, ele passou, e beleza, manteve, manteve certinho. E agora, um outro teste vai ser se eu venho aqui, e se eu passar uma lista vazia. Então, também é pra ele funcionar, se eu vier aqui, realmente nesse cara, e passar aqui um newListId, porém vazio, sem nada. É pra funcionar, é pra atualizar, e é pra deixar o nosso genro sem nenhum relacionamento, nem no banco, nem no output. Então, aqui no output, categoria should have count zero. ExpectedCategoryIds, já não preciso disso. OpenRelatedCategoriesFromOutput, beleza, fazer isso aqui, e toBeEquivalentTo, vamos fazer a mesma coisa, né?

**[05:19]** Tem que ser equivalente a uma zerada. Ok, from the day, aqui também tem que ser equivalente a nada. Vamos ver então. Opa, só fazer esse carinha aqui também, né? E agora, withEmptyCategoryIdsCleanRelations, né? Limpa as relações. Ficou meio grande, mas acho que tá entendível aí o nome, né?

**[06:05]** Vamos lá, vamos rodar esse carinha aqui também. Vamos ver se vai rodar. Run. E passou, realmente zerou. Vamos rodar todos pra ver se vai tudo bonitinho. Beleza. Bom, agora a gente já fez os testes, né? Os testes dos casos ok, os testes dos casos de problemas, eventuais problemas, deu um encontrado, né? Quando eu não passo o parâmetro dos ids de categorias, ele mantém o que estava antes. Então, perfeito. Nosso updateGeneral tá ok. Nas próximas aulas a gente parte para os próximos use cases aí.

**[06:51]** Na próxima aula a gente já estarta o deleteGeneral, então. Beleza? Bom, muito obrigado por estar comigo em mais uma aula e até a próxima, hein? Abração, valeu!

---

← [Teste integrado do UpdateGenre quando o genre não existe](../m09-genres-infra-interface-adapters/f336-m09-a35-teste-integrado-do-updategenre-quando-o-genre-nao.md) · [Teste integrado delete Genre](../m09-genres-infra-interface-adapters/f336-m09-a37-teste-integrado-delete-genre.md) →
