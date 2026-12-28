---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Agregado video"
aula: 2
titulo: "Criando a entidade video"
duracao: "08:45"
status: transcrita
conteudo_id: 12651
video_id: "f9ae10ac-d402-4a9c-b5b3-f87e69ee430c"
temas: []
---

# Criando a entidade video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Agregado video](f334-m19-agregado-video.md)

← [Testes da entidade video](../m19-agregado-video/f334-m19-a01-testes-da-entidade-video.md) · [Adicionando validações e valores padrão no video](../m19-agregado-video/f334-m19-a03-adicionando-validacoes-e-valores-padrao-no-video.md) →

## Transcrição

**[00:00]** Bom, dando continuidade então, aqui a gente vai agora lá para o nosso domain e vamos criar um pacote novo chamado vídeo. E dentro dele vamos criar uma classe chamada vídeo. Eu vou até o admin, fiz um shift para o admin e vou copiar isso aqui que a gente vai utilizar. Isso aqui vai ser muito útil aqui. Primeiro atributo é o id, title description, launted at, duration, rating, created at, updated at, aí aqui o banner na verdade vai ser uma string, thumbnail string, thumbnail half string, trailer string, isso aqui tudo é string, isso aqui é tudo da string, isso aqui também string e string com exceção do rating que a gente vai ter que trazer, vou copiar e vou colar aqui pra dentro de vídeo a gente até já tem já temos o off a partir da label, name já temos aqui então alguns caras,a deixar não vamos mexer com isso vamos criar então o construtor é ao time certe construtor com tudo isso aqui bastante coisa em vamos aproveitar para quebrar a linha então, alt j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j j vai ser tá isso aqui e aí depois a gente vai chamar que o céu se validez

**[01:47]** depois a gente vai criar ele vamos criar os getters tudo isso do tipo record style beleza então aqui já praticamente parou deveria parar de quebrar, pera aí, ah tá, não parou ainda porque a gente ainda não tem o public static vídeo with return new video, agora sim ele para de quebrar, só que Então, o if com tudo isso aqui. Agora a gente vai simplesmente pegar isso aqui tudo.

**[02:36]** Basicamente, ir até o final e voltar copiando isso aqui pra passar pra cá. Com a diferença que a gente vai ter que acertar aqui. Beleza. Show de bola. Então já estamos passando aqui. Já estamos passando tudo pro vídeo. A ordem aqui tá só um pouquinho diferente. Vamos ver onde tá o created at e o created yet. Tá abaixo do published. Então, abaixo do published então abaixo do published e deixa eu ver id, description duration open, id, description duration ah tem o rating o rating também está aqui em ordem errada e esses três estão lá no final Categories, Genres e Members vamos trazer o Members pra cima e Cast Members e chamar dessa forma, então Members forma, então, members, genres, cast members, show de bola, e aqui a mesma coisa, então, genres, cast members, show de bola, aqui tem que arrumar também, é isso isso então vamos dar o nosso teste para garantir que o povo ataca esse cara um optional e também não é assert true né, assert equals pra tudo deixa eu trazer aqui expected banner, expected thumbnail, expected thumbnail off.

**[04:55]** Boa. Vamos ver o que mais que tá quebrando. Vídeo, vídeo, trailer, banner. Vamos ver a ordem aqui. Ví thumbnail tá diferente então é vídeo trailer banner thumbnail thumbnail ralph aqui tem que ser a mesma coisa então vídeo trailer banner thumbnail eu também nem o rol o vídeo trailer banner vídeo trailer banner e aqui vídeo trailer banner show de bola agora agora deu certo então agora passou com sucesso então já temos o o básico aqui da nossa entidade, ainda temos que fazer outros helpers, então vamos aproveitar para fazer aqui um que recebe um que recebe vídeo e devolve uma nova instância, então return with e aí passando em vídeo.id vídeo.title deixa eu ver se a gente consegue agilizar isso de alguma forma out insert não, não dava, tem que ser na mão mesmo vídeo.description vídeo.launched-edge

**[06:38]** vídeo.duration estou indo no que a IDE está me sugerindo, launchadget duration, beleza, rating, Published. Vídeo. Trailer. Banner. Thumbnail. Thumbnail Hoth.

**[07:24]** Categories. thumbnail, thumbnail of, categories, cast members e gênero. O que faltou aqui? Vai ser difícil né id, title, description id, title, description, laudedat, duration, rating, laudedat, duration, rating opened, published ah, faltou as datas created at updated at ai, agora sim e a gente também pode deve né, na verdade construir um teste para isso aqui. GivenValidVideo, whenCoveredIfFullInstanceAge.

**[08:15]** Esse aqui é o vídeo. E aí, finalVarActualVideo igual a Video With Video E esse aqui a gente vai mover pra cima Show de bola, vamos rodar os dois testes E eles estão passando com sucesso Então já temos o básico da nossa quantidade De vídeo aqui Até breve

---

← [Testes da entidade video](../m19-agregado-video/f334-m19-a01-testes-da-entidade-video.md) · [Adicionando validações e valores padrão no video](../m19-agregado-video/f334-m19-a03-adicionando-validacoes-e-valores-padrao-no-video.md) →
