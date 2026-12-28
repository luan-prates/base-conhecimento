---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Vídeos - Repository"
aula: 34
titulo: "Implementando a busca textual do VideoRepository"
duracao: "04:53"
status: transcrita
conteudo_id: 10397
video_id: "44d845eb-609d-44d6-8f8b-5360a9536af4"
temas: []
---

# Implementando a busca textual do VideoRepository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Vídeos - Repository](f336-m17-videos-repository.md)

← [Testando a busca textual no Video Repository](../m17-videos-repository/f336-m17-a33-testando-a-busca-textual-no-video-repository.md) · [Testando a ordenação da busca no Video repository](../m17-videos-repository/f336-m17-a35-testando-a-ordenacao-da-busca-no-video-repository.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. E essa aula que a gente vai dar para o segmento, na última aula a gente fez o teste ali do search by title e ele ainda não está funcionando, porque a gente não implementou, e essa aula aqui a gente vai implementar. Vai ser uma aula relativamente rápida, a gente só vem pegar aqui o search by title, lembrando, o search by title ainda não é aquele search que o usuário final vai fazer, por exemplo, o usuário comum que entra na Netflix, tem que buscar o filme, buscar por categorias, etc. Esse search aqui vai ser do painel de administração, ele não vai ser o search, de fato, das buscas ali. Esse cara vai ter depois um serviço, como eu acho que é o search e tudo mais, ok? Então, bora lá, a gente já tem aqui alguns nomes, a gente já tem alguns carinhas aqui que a gente vai receber e que tem que retorná-los, né? Vou satisfazer esses caras aqui.

**[00:47]** A gente criou aqui o repositório e aí veio aqui o search, que é esse cara aqui. Belezinha, né? O search, o que ele está fazendo aqui até então, que a gente fez, né? A gente pega as páginas para fazer a paginação, a gente pega aqui a carry, depois a gente dá um count e depois a gente gera os itens aqui. Até aí, tudo bem. A gente vai ter que alterar a carry aqui, né? Então, o que a gente vai fazer? A gente vai fazer if input, e aí, na verdade, a gente... é o isNull or empty, mas a gente pode vir aqui e fazer o string.isNull or whitespace também, whitespace a gente pode ignorar. Na verdade, eu só vou entrar aqui se não for, né? if not isNull or whitespace, aí o nosso input.search E aí, a gente vem aqui, né? Caso esse cara tenha vindo algo e ele não esteja vazio, o que eu faço?

**[01:40]** Vamos ver aqui se o nosso pilot já entendeu o que eu queria fazer. Ele vem aqui e dá um carry, né? carry.var titleContainsInputSearch É, por enquanto a gente está procurando só pelo title, então é isso mesmo. Onde o title contém o nosso input.search. Belezinha. E aqui eu vou só para ficar melhor, né? Vou dar um 4rr e chamar esse cara de vídeo. Até aqui, tudo bem. E em tese, agora, é para ele rolar, né? Vamos lá, teste explorer, vamos rolar esse cara e vamos ver se vai dar certo. Agora sim é para ele fazer a busca bonitinha. E, boa, está buscando certinho, né? Conseguiu trazer todos, né? Uma coisinha que eu vi aqui que a gente não tem é o teste trazendo zero, né?

**[02:29]** Deixa eu verificar, tá? Se não é eu que estou viajando aqui ou se a gente realmente não tem, né? Vamos ver esse teste aqui. E aqui eu não tenho algum teste que não me traga nada, né? Acho que eu vou criar um teste novo para esse cenário. Tanto o teste para o cenário aqui. Bom, quando eu não passar nada, eu quero que ele me retorne tudo, né? E aí o tudo vai ser o quê? Esse primeiro número aqui é o PI, né? Página 1. Quantidade por página é de 5. Express quantos itens returned. Espero que ele me retorne 5, porque eu peguei a página inteira. E a quantidade total de itens vai depender de quanto eu direi, né?

**[03:15]** 1, 2, 3, 4, 5, 6, 7, 8, 9. Então 9 itens. E esse aqui vai ser quando for vazio. Vamos ver. Quando eu passar a busca vazia, se ele realmente vai respeitar esse carinha que eu fiz agora. Eu acho que ele nem apareceu aqui, né? Mas deve aparecer já já. Search vazio. Vamos buscar de novo. E belezinha, mesmo search vazio aqui deu certo. Um outro cara também que a gente pode fazer é um search que não retorna nada, né? Então eu vou pôr aqui um teste. E aí aqui, posso falar que vai ser o page.

**[04:01]** Na verdade o page é 1 de 5. Vai retornar 0 e o total 0. É isso que eu espero. Vamos ver. Acho que também ele vai compilar pra ele aparecer. Boa. Deixa eu executar aqui em cima, né? Pra ele executar tudo e a gente vê que a gente tá tudo certinho. E belezinha. Inclusive, quando for 0, tá vindo zerado também. Quando eu passo busca vazia, vem tudo que tem. Tá certinho. Então tá tudo ok aqui pra gente na busca textual também. Belezinha? Bom, na próxima aula então a gente parte ali pra ordenação. E lembrando que depois a gente também vai ter a parte da gente testar se ele tá trazendo com os relacionamentos ok.

**[04:48]** Beleza? Bom, brigadão por estar comigo mais uma aula e até a próxima. Valeu!

---

← [Testando a busca textual no Video Repository](../m17-videos-repository/f336-m17-a33-testando-a-busca-textual-no-video-repository.md) · [Testando a ordenação da busca no Video repository](../m17-videos-repository/f336-m17-a35-testando-a-ordenacao-da-busca-no-video-repository.md) →
