---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Python ( Back-end )"
modulo: "Video"
aula: 1
titulo: "Introdução"
duracao: "04:49"
status: transcrita
conteudo_id: 15037
video_id: "17afce8b-237c-4c63-a97c-fc8e5ae13e4a"
temas: []
---

# Introdução

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Python ( Back-end )](../f342-microsservico-api-do-catalogo-com-python.md) › [Video](f342-m10-video.md)

← [Testes para ListGenre](../m09-genre/f342-m09-a11-testes-para-listgenre.md) · [SaveVideo](../m10-video/f342-m10-a02-savevideo.md) →

## Transcrição

**[00:00]** Pessoal, chegamos finalmente no nosso último domain model aqui, digamos assim, de vídeo. E para isso eu queria fazer uma breve revisão sobre o nosso diagrama C4 para vocês lembrarem que esse vídeo vem aqui da direita. Lembra que a gente tinha aqui o nosso admin do catálogo de vídeos? Então é aqui que esse vídeo vai ser registrado no fim das contas. E aí hoje em dia a gente tem toda essa arquitetura do Kafka Connect, interagindo com esse nosso MySQL e fazendo o sync dos dados para o nosso Elasticsearch e por fim sendo exposto para uma API. E além disso, eu queria mostrar para vocês que a gente vai fazer algo um pouquinho diferente e aqui eu fiz um diagrama de sequência muito simples, tá bom? Porque lembra que o vídeo tem aquelas várias relações, eu estou até com ele aqui aberto lá no nosso outro repositório, o CodeFlix Catalog Admin.

**[00:50]** Lembra que ele tinha aquelas relações com, por exemplo, catégoras, genres, e até algumas relações com outros objetos, como banner, thumbnail e tudo mais. E eu queria fazer algo diferente para evitar eu ter que fazer vários syncs de várias tabelas, ou seja, eu teria que fazer o sync da tabela vídeo-categorias, vídeo-genres, vídeo-cast-members, enfim, seriam muitas relações da tabela banner, por exemplo, eu vou mudar um pouco como a gente faz para buscar os dados relacionados a um domínio de vídeo. E para isso a gente vai fazer justamente aquela solução, digamos assim, utilizando uma requisição HTTP. Então o que vai acontecer é como se tivesse uma outra setinha aqui, deixa eu mostrar na verdade aqui na nossa API, vai ter uma outra setinha que leva aqui para a nossa API admin do catálogo de vídeos, tá bom? Então lembrando que aqui a gente está pensando em microserviços e é normal que microserviços se comuniquem entre si.

**[01:42]** Então está tudo bem, a gente tem uma requisição sendo feita dessa API para o nosso back-end aqui de administração. Então aqui está o diagrama de sequência mostrando mais ou menos o que vai acontecer. Toda vez que o nosso MySQL Derabase tiver uma mudança, seja uma inserção ou update por exemplo, que são os eventos principais que a gente está se preocupando agora, esse Debus Business Connector vai fazer o que ele já faz, que é publicar um novo evento aqui para o vídeo topic, ou seja, para o tópico de vídeo isso aqui no nosso Kafka Broker e do nosso lado a gente vai implementar ou na verdade a gente até já tem um código implementado eu só vou passar pelo código com vocês explicando como ele foi implementado um consumer que vai ficar literalmente consumindo eventos que cheguem nessa fila aqui, tá bom? De criação e update.

**[02:27]** E esse consumer é quem vai fazer um trigger do save vídeo use case. E esse use case, por sua vez, então perceba que o vídeo é o único que vai ter um use case de save, além do use case de list, é claro, ele vai fazer um get na nossa API, lá no catalog admin, tá bom? Buscando outros dados, por exemplo, de categorias, castmembers, gêneros e banner do nosso vídeo. Um detalhe importante é que apesar do nosso vídeo ter vários outros atributos aqui também, eu estou simplificando um pouco, não estou colocando openers, não estou colocando publish, estou deixando uma versão um pouquinho diminuída só para a nossa API não ficar gigante e vocês vão entender que no fim das contas o conceito é só aplicar o mesmo conceito em todas essas outras entidades, tá bom? Então a princípio a gente vai estar se preocupando só com o banner, mas claro que você poderia também pegar o URL de qualquer um desses outros objetos aqui associados ao vídeo.

**[03:14]** Vamos estar pegando todas essas categorias, gêneros e cast members, mas a gente vai estar só se preocupando com título, descrição e launch year e rating do vídeo, tá bom? Enfim, uma versão reduzida, mas que não muda muita coisa se você quisesse adicionar mais coisas ao nosso vídeo, beleza? Então até eu coloquei aqui, opa, nas nossas notas, deixa eu voltar, coloquei mais ou menos aqui o que a gente vai ter de resposta, e aqui tem até um exemplo de como a gente espera que fique essa resposta, tá bom? Então você vai ver que, olha, tem o ID, tem o título, tudo mais, as categorias, os gêneros e esquece members, tá bom? Então basicamente essa é a resposta que a gente vai ter da nossa API do cliente e um detalhe importante é que você vai perceber que aqui eu tenho o banner URL, a URL do banner ou seja, para o nosso cliente que está interagindo com a nossa API aqui, ele interagindo com a nossa API de catálogo de vídeos ele não tem acesso a todos aqueles outros dados que a gente tinha lá no admin do catálogo de vídeos, tá bom?

**[04:07]** Então admin via raw location, encoded location tudo isso. Aqui para o nosso usuário, a gente só vai para o nosso cliente front-end, a gente só vai exportar o banner URL tá bom? Não vai ter que mostrar todos aqueles outros dados dele, tá bom? Então com isso aqui já é o suficiente para a gente entender um pouquinho a introdução aqui do que a gente vai fazer com o nosso domínio de vídeo. Não vão ser aulas muito longas, muito complicadas, tá bom? O código do consumer eu vou deixar até aqui implementado. Ele tem testes e tudo mais. A gente vai passar por ele. Eu só optei por não implementar ele todo aqui como live code porque senão as a

---

← [Testes para ListGenre](../m09-genre/f342-m09-a11-testes-para-listgenre.md) · [SaveVideo](../m10-video/f342-m10-a02-savevideo.md) →
