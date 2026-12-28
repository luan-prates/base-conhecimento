---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Vídeos - Repository"
aula: 27
titulo: "Testando corner cases do GetIdsListByIds no castMemberrepository"
duracao: "02:54"
status: transcrita
conteudo_id: 10390
video_id: "f9a7d4db-8079-4b6f-bfdd-99efb9b46a19"
temas: []
---

# Testando corner cases do GetIdsListByIds no castMemberrepository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Vídeos - Repository](f336-m17-videos-repository.md)

← [Implementando o GetIdsListByIds no castMemberrepository](../m17-videos-repository/f336-m17-a26-implementando-o-getidslistbyids-no.md) · [Testando a busca básica do Video Repository](../m17-videos-repository/f336-m17-a28-testando-a-busca-basica-do-video-repository.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nesta aula, a gente vai dar continuidade, né? Na última aula ali, a gente implementou o nosso GetIDsListByIDs e agora, então, a gente vai implementar o... Na verdade, vai continuar essa implementação, né? Vai ser o mesmo teste, mas agora a gente vai fazer um teste, na verdade, pra ver se quando eu passo um ID que não está, ele realmente não traz, né? É pra ele não trazer se eu passar um ID a mais, ou se eu passar dois IDs a mais. Então, vamos lá. Vamos ver esse carinha aqui. Vai ser um teste bem parecido com o que a gente já tem, na verdade, aqui no Cache Members, né? Então, eu posso copiar esse cara. Vou copiar esse cara aqui. Vamos lá. Vamos apagar aqui. E vamos mandar bala com esse cara.

**[00:47]** Beleza. Aqui a gente tem o nosso GetIDsListByIDs, né? A gente vai por returns only the IDs that match. Retornar somente aqueles IDs, né? Que não match. E é o que a gente espera, de fato. Então, se eu pego aqui e passo, na verdade, eu vou passar até o quarto ID. E também vou passar uns outros IDs nada a ver aqui. Só ver aqui o guide.newGuide. Então, novamente, guide.newGuide. E novamente, guide.newGuide. Beleza. E aqui também eu vou passar, na verdade, vou criar uma outra lista.

**[01:33]** Com expected IDs, né? Expected IDs. E aí o expected IDs vai ser só aqueles que eu tenho, de fato. Aqui. E vamos ver esses outros carinhas aqui. Beleza. Continuando aqui, então, eu vou criar o repositório, igual fiz da outra vez. E eu vou lá e mando o ID to get que vai passar essa galera toda. E aí, ao final, eu preciso ver se retornou aqui. Somente os IDs esperados. Expected IDs. E aqui também se são eles que vieram, né? Enfim, esse teste é bem mais tranquilo. É só pra gente passar uns IDs a mais e ver se não vai dar nenhum problema. Se não vai dar exception, se não vai retornar coisa errada. Se vai retornar bonitinho, sempre. Vamos lá, então. Vamos ver. Cadê nosso carinha?

**[02:18]** Esse carinha aqui, na verdade, só pra garantir que não quebrou nada. A gente vai lá e roda tudo. Vamos ver. Que boa! Belezinha! Então, tá tudo passando aqui, beleza? Bom, e é isso, né? Essa aula acabou sendo bem rapidinha. Mas é isso aí. Só pra gente fechar esse último teste. E aí nas próximas aulas, tudo dando certo aqui. Na verdade, eu acho que a gente já fechou todos os repositórios. Na próxima a gente volta lá pra repositório do vídeo. E vai pra cima da consulta também, belezinha? Obrigadão por estar comigo em mais uma aula e até a próxima. Valeu!

---

← [Implementando o GetIdsListByIds no castMemberrepository](../m17-videos-repository/f336-m17-a26-implementando-o-getidslistbyids-no.md) · [Testando a busca básica do Video Repository](../m17-videos-repository/f336-m17-a28-testando-a-busca-basica-do-video-repository.md) →
