---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Vídeos - Repository"
aula: 29
titulo: "Implementando a busca básica do Video Repository"
duracao: "04:36"
status: transcrita
conteudo_id: 10392
video_id: "00f6222f-11f1-4314-9b45-89acaee95886"
temas: []
---

# Implementando a busca básica do Video Repository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Vídeos - Repository](f336-m17-videos-repository.md)

← [Testando a busca básica do Video Repository](../m17-videos-repository/f336-m17-a28-testando-a-busca-basica-do-video-repository.md) · [Testando a busca vazia](../m17-videos-repository/f336-m17-a30-testando-a-busca-vazia.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Sejam muito bem-vindos, muito bem-vindos a mais uma aula. Nesta aula, então, a gente vai implementar. Na última aula, a gente só veio aqui e fez o teste. Nesta aula, a gente vai partir, então, para a implementação deste carinha, beleza? E, bom, vamos lá, então. Vai ser lá no nosso repository, né? Aqui, vídeo repository. Cadê o nosso vídeo repository? Este carinha aqui. A busca não está implementada ainda. E a gente vai implementar. E a gente vai começar implementando dessa maneira mais básica, né? Trazendo os carinhas que a gente tem, que é o suficiente para o teste passar. Bom, na verdade, eu vou só fazer em bloco. A gente já sabe que vai acabar tendo um pouquinho a mais de coisinhas para fazer daqui a pouco. Mas, então, é, vou até seguir aqui o que ele já me trouxe aqui.

**[00:49]** Aqui eu vou retornar o vídeos. Na verdade, isso aqui está certo. Return videos, né? Include, trazer o trailer, também trazer a mídia. Acho que este carinha a gente colocou lá no auto-include, não colocou? Só confirmar se eles estão lá no auto-include. Cadê o vídeo? Vídeo configuration. Auto-include. Belezinha. Então, está no auto-include. Vamos voltar aqui. Search Async. Estava doidão aqui, né? Fiz uma coisinha aqui que não... Mas aí a gente está aqui no Asnotracking, a gente passou vídeos, Asnotracking, ponto, Tulich Async. E já era, Tulich Async. E aí eu passo aqui o nosso Cancelation Token.

**[01:37]** E, boa. Deixa eu só ver aqui se a gente consegue... Na verdade, por enquanto, acho que dá para ir de Expression Method mesmo. E ali ele está falando que vai ser no Task, né? Acho que... Ah, tá. Minuto, minuto. Vamos precisar de fazer um bloco aqui. Porque, na verdade, eu não vou retornar estes caras, né? Estes caras são os Items. Então, eu venho aqui, var Items, igual a estes carinhas aqui. Belezinha. E aí, a gente vai ter que retornar um Output, né? Aqui eu posso falar, então, que é Async, este cara. Aqui é Tulich Async, então eu dou um Algorithm. E, bom. E aí eu retorno Return new.

**[02:22]** E aqui a gente tem algumas coisinhas, né? Vamos lá. Ele já pegou que vai ser um Search Output. Ou não pegou porque não estava aparecendo, né? Mas vamos dar um new aqui, Search Output. Return new Search Output. Tá reclamando porque vai ter os carinhas, né? Então, primeiro, CurrentPage. CurrentPage a gente pode trazer com o que veio no Input mesmo. Que vai ser o Page, beleza. PerPage também. Vamos mandar o que veio no Input. PerPage, beleza. Bom, total. A gente pode dar um Items.Count. Items.Count ali, tranquilinho. E aqui tudo certo. Então, este cara, este cara e este cara tudo certo.

**[03:12]** E, por fim, os nossos Items mesmo, né? Então, os nossos Items a gente pode pôr aqui os próprios Items aqui. Em tese, era para este carinha dar certo aqui. Use generic type search query. Ah, tá. Precisava ter passado o vídeo aqui, né? E, beleza. Em tese, né? Por enquanto, é isso aí que a gente precisa. Retornar o novo dos carinha aqui. E, boa. Aqui só, me surpreende, ele não está pegando se eu passar assim. Será que agora vai pegar? É, me parece que sim. Então, bom. Aí, por hora, né? A nossa primeira busca é isso e está belezinha. Vamos só rodar aqui para ver. Em tese, dá para passar.

**[04:07]** E, boa. Está passando. Então, beleza. Essa aula ficou meio curta, mas é mais ali a implementação. A gente fez a implementação inicial, né? Até então, a gente estava com a busca trouxa. Estes campos, ela trouxe os campos. Está belezinha. Na próxima aula, a gente parte, então, para elaborar um pouco mais. Na próxima aula, na verdade, a gente faz a questão da busca vazia. E aí, depois, a gente parte para a paginação. Depois, para a busca pessoal. E por aí vai. Belezinha. Obrigadão por estar comigo mais uma aula. E até a próxima. Valeu. Abraço, hein?

---

← [Testando a busca básica do Video Repository](../m17-videos-repository/f336-m17-a28-testando-a-busca-basica-do-video-repository.md) · [Testando a busca vazia](../m17-videos-repository/f336-m17-a30-testando-a-busca-vazia.md) →
