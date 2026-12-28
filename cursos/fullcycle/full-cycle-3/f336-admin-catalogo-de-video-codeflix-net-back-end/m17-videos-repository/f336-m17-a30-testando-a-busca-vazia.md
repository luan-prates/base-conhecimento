---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Vídeos - Repository"
aula: 30
titulo: "Testando a busca vazia"
duracao: "02:47"
status: transcrita
conteudo_id: 10393
video_id: "cd45f964-7098-4f37-b6a0-9d5a5f660ab4"
temas: []
---

# Testando a busca vazia

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Vídeos - Repository](f336-m17-videos-repository.md)

← [Implementando a busca básica do Video Repository](../m17-videos-repository/f336-m17-a29-implementando-a-busca-basica-do-video-repository.md) · [Testando a paginação na busca do Video Repository](../m17-videos-repository/f336-m17-a31-testando-a-paginacao-na-busca-do-video-repository.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo e muito bem-vinda a mais uma aula. E nessa aula o que a gente vai fazer, então, é a busca simples ali, porém a busca vazia, né? Só para garantir que a busca vazia não está quebrando nada, não está dando exception, não está dando nenhum erro ao tentar instanciar nenhum objeto. Só para garantir isso, né, vai ser uma aula bem rapidinha, só para a gente deixar esse cara também no jeito. Vamos lá no nosso vídeo repositório de teste. A gente copia esse cara aqui, mas a gente não vai precisar de todo ele, né? Search, e aí a gente deixa, né? Search returns empty when empty. Retorna vazio quando estiver vazio, né?

**[00:48]** Quando a gente não tiver nada para retornar, não retorna nada, ele está tranquilo, belezinha? Bom, então aqui o que eu vou fazer, na verdade, né? Esse exemplo aqui eu já não preciso encaixar, então já posso encaixar toda essa parte aqui. Botei o nosso xdbcontext, né? Criar o xdbcontext, beleza? Vídeo repositório, instanciar o vídeo repositório, vou passar aqui o nosso input. Ele vai bater lá, vai buscar esse cara. E o que eu preciso aqui? Esses dois carinhas aqui eu realmente preciso que eles se mantenham. O total eu espero que volte zero, porque está vazio, está tudo vazio, né? Items should not be null, realmente, para não ser null. E a itens tem que ter a pontagem de zero, né? Não é para retornar ninguém, é para ficar tudo zerado, sem nada. Só para a gente ver, né?

**[01:35]** E aí para a gente garantir que esse comportamento, que quando estiver vazio não vai quebrar nada, vai continuar mesmo a gente alterando aí os próximos testes, né? Fazendo coisas mais elaboradas, ok? Vamos ver aqui então. Vamos lá no nosso teste. Está aqui o nosso carinha, vamos rodar para ver. Em tese é para ele já estar sendo, né? Esse teste já está passando, porque em tese, quando estiver vazio, é para realmente estar retornando vazio. Então, beleza, passou. Vamos só para garantir rodar todo mundo novamente. Opa! Search returns empty when empty. E dessa vez ele quebrou. Ah, acho que aqui, né? Coloquei true, na verdade, é falso, né? Porque eu quero que ele zere e recrie. Então, vamos rodar tudo novamente. Que bom que eu rodei tudo aqui, né? A gente já conseguiu pegar esse cara aí, que estava falho.

**[02:25]** Mas agora sim, todo mundo passando. Então, beleza. O teste aí, quando não tiver nada, né? Na nossa persistência, vai retornar vazio e não vai quebrar nada. Vai estar rodando tranquilinho, beleza? Essa aula aqui era mais para testar isso mesmo, né? Eu fiz ela separada só para também não juntar com outra. Mas na próxima aula a gente parte então para a questão de paginação, beleza? Obrigadão por estar comigo e até a próxima. Tchau.

---

← [Implementando a busca básica do Video Repository](../m17-videos-repository/f336-m17-a29-implementando-a-busca-basica-do-video-repository.md) · [Testando a paginação na busca do Video Repository](../m17-videos-repository/f336-m17-a31-testando-a-paginacao-na-busca-do-video-repository.md) →
