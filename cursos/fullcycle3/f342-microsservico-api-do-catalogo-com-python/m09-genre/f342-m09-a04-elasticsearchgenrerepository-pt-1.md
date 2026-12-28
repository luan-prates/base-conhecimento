---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Python ( Back-end )"
modulo: "Genre"
aula: 4
titulo: "ElasticsearchGenreRepository pt.1"
duracao: "02:03"
status: transcrita
conteudo_id: 15029
video_id: "f81a3611-55de-47d2-a29f-3dfb6f5fe34f"
temas: []
---

# ElasticsearchGenreRepository pt.1

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Python ( Back-end )](../f342-microsservico-api-do-catalogo-com-python.md) › [Genre](f342-m09-genre.md)

← [Caso de uso ListGenre](../m09-genre/f342-m09-a03-caso-de-uso-listgenre.md) · [API genres](../m09-genre/f342-m09-a05-api-genres.md) →

## Transcrição

**[00:00]** Oi pessoal, antes da gente implementar o nosso repositório, eu esqueci de um detalhe aqui no domínio de gênero que eu quero sim ter um conjunto de UUIDs representando as categorias associadas a um gênero, tá bom? Isso é a mesma lógica que a gente tinha lá no CodeFlix Catalog Admin Então o gênero tem várias categorias associadas Porém, essa é a parte 1 do nosso repositório e por enquanto a gente vai simplesmente retornar um conjunto vazio para esse atributo, tá bom? Então, vamos copiar aqui, na verdade, opa, não é o gênero repository, eu quero copiar o ElasticsearchCastMemberRepository, tá bom? E vou mudar aqui para gênero. E aí tem que fazer todas as atualizações necessárias para gênero, né? Então a gente vem aqui, tem que trocar o nome dele, claro, para gênero ele herda de gênero repository, aí tem que importar, aqui é gêneros, o nosso tópico e a gente pode até confirmar o que a gente colocou aqui no nosso sync, perfeito, é gêneros mesmo e aí vamos atualizando conforme necessário, olha só, cast mem sortable fields, na verdade é gener, sortable fields.

**[01:09]** Então, importei aqui, direction é essa, ele tem que retornar uma lista de gêneros, não cast member, vamos importar o nosso domínio, aí isso aqui é quase tudo igual, porém, em fields, a gente não tem type, tá bom? Então, a gente faz o search só em name, que é o único field que importa ali para a gente, beleza?? E aí aqui a gente tem tudo igual, o hits, já no nosso index, parsed entities, e aqui tem um detalhe que eu não posso fazer isso aqui diretamente, porque esse objeto aqui, ele não tem o atributo categories, por exemplo. Então o que eu posso fazer aqui é algo como categories igual a um conjunto vazio por enquanto, tá bom? Só pra satisfazer esse meu objeto aqui. Então por enquanto assim tá bom pra gente para satisfazer esse meu objeto aqui. Então, por enquanto assim, tá bom para a gente. E a gente vai seguir deixa eu ver, acho que é só isso que a gente precisava atualizar do nosso repositório e fechamos aqui. Lembrando que a relação a gente vai fazer mais para frente, tá bom?

**[01:56]** Então, por enquanto, assume que o gênero não tem nenhuma categoria ou só tem sempre um conjunto vazio. E mais para frente a gente vai resolver esse problema.

---

← [Caso de uso ListGenre](../m09-genre/f342-m09-a03-caso-de-uso-listgenre.md) · [API genres](../m09-genre/f342-m09-a05-api-genres.md) →
