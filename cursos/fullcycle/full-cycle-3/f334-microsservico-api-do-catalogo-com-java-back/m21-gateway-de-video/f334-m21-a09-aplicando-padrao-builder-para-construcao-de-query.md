---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Gateway de video"
aula: 9
titulo: "Aplicando padrão builder para construção de query dinâmica"
duracao: "10:47"
status: transcrita
conteudo_id: 12680
video_id: "1556c044-185b-422f-b46f-e8355bb71bc3"
temas: []
---

# Aplicando padrão builder para construção de query dinâmica

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Gateway de video](f334-m21-gateway-de-video.md)

← [Implementando o método findAll do gateway de video](../m21-gateway-de-video/f334-m21-a08-implementando-o-metodo-findall-do-gateway-de-video.md) · [Implementando o getbyid do rest client de video](../m22-rest-client-de-video/f334-m22-a01-implementando-o-getbyid-do-rest-client-de-video.md) →

## Transcrição

**[00:00]** Olá pessoal tudo bem? Sejam todos muito bem vindos a mais uma aula e bom vamos agora melhorar o nosso findall porque aqui a gente tem um salsichão de coisa e dá pra gente fazer melhor para ficar um pouquinho mais enxuto esse método e mais reutilizável então vamos abrir aqui ele a gente vai criar aqui na camada de vídeo um cara chamado é vídeo query builder esse cara ele não é extensivo ele tem o seu construtor vídeo query builder recebendo option e aí é opt ele recebe uma lista de options e quem é esse option? esse option na verdade ele é uma public interface option que é stands de consumer que recebe um vídeo query builder e aí basicamente né esse cara ele tem uma propriedade que é uma lista de query query do DSL, então aqui must aqui this.must é igual a new ArrayList e for é option opt de opts

**[01:41]** a gente vai basicamente opt.assert this a gente vai basicamente opt.assertDisk a gente vai passar a construção dele mesmo e aí, quem que são esses options? esses options basicamente são as nossas construções aqui então vamos trazer primeiro esse aqui ah, e faltou um detalhe a gente pode ter um método aqui pra ajudar public ela pode, na verdade ela recebe um query, e aí basicamente retorna dis, mas o que ela faz é dis.must.addAquery aqui.

**[02:40]** Beleza? Então a nossa interface, o método helper must must o construtor que recebe uma lista e agora a gente vai definir aqui todas todos os métodos helpers que a gente vai poder reutilizar então o primeiro deles que retor ele vai retornar um optional, então o optional ele na verdade é um consumer que recebe um VideoQueryBuilder e faz alguma coisa. Então se a gente fosse fazer a implementação dele, ele seria isso aqui, e aqui dentro a gente faria ó é diz o melhor vídeo quer e builder ponto mas essa querem né ou seja deixando um bote aqui que é justamente é pra pra adicionar aqui um critério só que como ele é um consumo a gente consegue deixar mais sintax sugar a ponto de ser uma lamb e a ponto de ser um v aqui né então na verdade não é builder e a gente tem o nosso o nosso primeiro cara aqui que mais que a gente tem? Vamos trazer aqui, ó.

**[04:06]** Isso aqui, ó. Cast members. Então, ó. Deixa eu duplicar essa linha aqui, ó. Containing cast members. E aí recebe um final set de string members. E aí faz basicamente isso aqui. só que vamos fazer a inversa né então if isEmpty return se for empty a gente vai retornar noop e quem quer o noop a gente vai definir aqui em cima private static final option noop igual a b que não faz nada ou seja ele simplesmente não faz nada do contrário ele vai pegar isso aqui e vai devolver b must esse cara aqui e values a gente vai trazer pra cá private static beleza, ó only published containing cast members aí a gente já pode fazer pros outros que são containing também, né então, ó containing categories e gêneras.

**[05:45]** Então, categories, se is empty senão categories, e categories aqui é gêneras, gêneras, gêneras, gêneras. Inclusive, a gente já pode substituindo aqui. Então, como é que vai ser esse cara final var a query builder igual a new video query builder só que ele recebe o consultor com as opções então o primeiro only published e a gente adiciona um import static aqui estática aqui. Depois, containingCastMembers a query.castMembers containingCategories a query.categories containingGenres a query.genres E a gente vai continuar, tá? Mas por fim, deixa eu só criar um outro método aqui que é o publicQuery ele vai se chamar build, que é basicamente trazer isso aqui, vamos trazer pra lá.

**[06:52]** Então é return query do must, e a gente já pode até substituir aqui, a query builder ponto build. Show de bola, tá ficando claro? E, basicamente, isso aqui a gente já portou então vou apagar vamos continuar, launched at vou até apagar aqui então, vou duplicar esse cara aqui é, launched at equals e aí boolean must vou colar esse cara aqui launchEdgeEquals e aí boolean must vou colar esse cara aqui e vai basicamente vir um launchEdgeEquals aqui que é um integer integer launchEdgeEquals e aí if igual a nulo retorna um noop e a gente já pode colocar aqui launchEditEquals requiere .launchEdit e apaga mais uma linha rating, então vamos colocar, vamos duplicar esse cara rating equal, e a gente vai colocar aqui então ele é uma string rating é igual a null ou ou rating.isblank retorna no op do contrário a gente vai utilizar ele como critério e vamos passar aqui show de bola se for nulo ou vazio e a gente chamou de

**[08:40]** rating equals então aqui ó rating equals eq equality.rating e aí mais um pra vala por fim, a busca por termos então, terms pode ser tanto termos quanto title or description containing title or description containing e aí é basicamente esse cara aqui né então terms se for nulo ou vazio retorna no op se não vai retornar isso aqui. E aí a gente só vai substituir aqui para terms e tirar um parênteses que tinha mais ali.

**[09:36]** Aqui a gente apaga e por fim a gente coloca ele aqui com a query.terms. E olha como ficou bem mais claro. Assim a gente coloca ele aqui com a query.terms. E olha como ficou bem mais claro, certo? Não, ficou muito melhor, né? E aí a gente até pode tirar isso aqui. Vamos rodar então todos os testes para garantir que tudo está passando. E aí ficou bem bacaninha aqui o nosso builder, então fica bem bem reutilizável, reaproveitável.

**[10:27]** Se a gente quiser criar um outro método findAll com outra assinatura, a gente consegue reutilizar e só fazer aqui o... e só utilizar os critérios que realmente a gente precisa. Bacana? Então é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Implementando o método findAll do gateway de video](../m21-gateway-de-video/f334-m21-a08-implementando-o-metodo-findall-do-gateway-de-video.md) · [Implementando o getbyid do rest client de video](../m22-rest-client-de-video/f334-m22-a01-implementando-o-getbyid-do-rest-client-de-video.md) →
