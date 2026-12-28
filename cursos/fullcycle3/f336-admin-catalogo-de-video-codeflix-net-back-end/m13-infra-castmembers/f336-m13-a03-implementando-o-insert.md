---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Infra CastMembers"
aula: 3
titulo: "Implementando o Insert"
duracao: "08:18"
status: transcrita
conteudo_id: 8903
video_id: "8918835f-ae30-4c26-9965-d1d4487c3ddb"
temas: []
---

# Implementando o Insert

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Infra CastMembers](f336-m13-infra-castmembers.md)

← [Teste do Insert CastMemberRepository](../m13-infra-castmembers/f336-m13-a02-teste-do-insert-castmemberrepository.md) · [Teste do Get](../m13-infra-castmembers/f336-m13-a04-teste-do-get.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, sejam muito bem-vindos, muito bem-vindos a mais uma aula. E vamos dar para o segmento aí implementar, né? Começar a implementar o nosso repository. Só uma pequena alteração aqui, né? Acabei deixando aqui o trait com categoria. Na verdade é cache member, né? Cache member repository. Ok. Então, aqui nos testes a gente aconsegue achar esse cara de maneira mais fácil. Aqui. Cache member repository. Tem o nosso insert, mas, bom, não vai nem rodar, né? Porque a gente tem que implementar ainda. Vamos lá. Ok. Então, vamos lá para a nossa implementação. Eu vou abrir aqui a pastinha de infra mesmo, só que lá do nosso source. Source, infrastructure, infra, repositórios.

**[00:45]** E aí a gente já tem aqui o category, o genre. Se a gente der uma olhadinha aqui. A gente seguiu a mesma linha, né? Implementou. Recebeu aqui por injeção o context. Colocou o context ali e a gente trabalhou sempre com o dbset. Dbset categories, a gente vem aqui e pega o set de categories. Ok. Então é isso que a gente vai fazer também. Vamos lá para o nosso novo carinha. Eu vou criar aqui. Add. Nuclead, né? Vai ser o nosso cache member repository. Cache member repository. Isso, ok. Vai ser public, né? Public. Vou remover todas as carinhas aqui. Beleza.

**[01:33]** E aqui o que eu farei, né? Bom, primeiramente aí a gente vai herdar da nossa it cache member repository. Repository. Ok. Vamos implementar aí a interface. A gente trouxe aí todas as carinhas. Eu vou passar o insert para cima, que é o primeiro que a gente vai fazer. Beleza. Trouxe aqui o insert. E bom, então vamos lá. Bom, como eu falei, a gente já precisava cumprir isso aqui. Então eu vou fazer um private read-only. Na verdade é private read-only.

**[02:24]** E vai ser o nosso contexto, né? Então private read-only. O cycle, na verdade está codeflix, né? Codeflix dbcontext, que a gente chama de context aqui. E aí a gente vai ter um outro carinha aqui também que vai ser private. Que vai ser o nosso dbset-cache-member. Dbset-cache-member. Que vai ser o nosso cache-member, né? Cache-members. Agora a gente colocou um aggregate na categoria, se eu não me engano, na categoria repository. A gente chamou ele de... Ah, categoria mesmo. Então vamos lá.

**[03:11]** Vai ser o nosso cache-members. E ele vai ser o nosso context.get, vou pegar aqui, na verdade é o set, né? Set. E aqui a gente pega o nosso cache-member. Cache-member. Ok, e aqui a gente importa esse dbset aqui do antframework, belezinha. Então, ok. Nosso context aqui está reclamando, né? Porque vamos criar um constructor aqui, já. Generate constructor com context. Belezinha, vou só trocar essa ordem aqui. Beleza.

**[04:03]** Bom, ok, aqui está reclamando que eu tenho que colocar o ponto e o vírgula aqui. E beleza. Bom, o context vai vir por injeção de dependência, aí a gente vai pegar o cache-members aqui, né? Que é o set cache-member. E a gente vem aqui e insere esse cara. Então aqui no insert, a gente pega. Vai ter o await aqui, né? Await. Cache-members, bom, insert, add, na verdade, né? Add async, a gente dá um add de maneira assíntro, né? Aqui dá um agregado em questão, agregate, e passa aqui o cancellation token. Cancellation token, igualzinho veio. E esse cara pode ser uma expression.

**[04:53]** E bom, pro nosso insert, é isso, não tem muito mais o que fazer, né? Na verdade, também, lá no nosso context aqui, a gente tem que colocar o nosso cache-members também. Vem aqui. Cache-members igual a set cache-member. Bom, vamos só ver aqui o que ele está dando. Cache-implicit convert type, Microsoft.Cache-members.db7. Que gênero é? Ah, nossa. Pô, que gênero aqui, né? Aí realmente. Bom, perfeito, então, agora a gente tem aqui um db7-cache-members, lá no nosso repositório.

**[05:42]** A gente está usando esse cara pra inserir. Na verdade, é que a gente pega pelo db7 aqui, porque fica mais fácil que a gente acessar direto, né? Então, fica um pouco mais tranquilo. Aqui também, de certa forma, eu poderia até usar um db-context, em vez de necessariamente ser o context desse cara, então, eu poderia fazer assim, também daria certo. Mas pra ficar um pouco mais fácil, mais justa, a gente usa esse carinha. Lá na categoria, deixa eu só ver se na categoria também fez esse carinha que a gente usou. Vou pegar o repositório. É, a gente pegou o db-context também. Então, ok, em tese está tudo certo. Vamos rodar o nosso teste pra ver se realmente está tudo certo. Vamos rodar, ele vai chamar o insert do repositório, e a gente vai ver. Bom, algum errinho aqui, vamos ver.

**[06:32]** CacheMemberRepository is a namespace, but is it like a type? CacheMemberRepository. É porque é onde eu estou, né? Então, vamos, na verdade, puxar aqui. Repository, igual. Esse cara, beleza. Então, aqui, se eu venho aqui, coloco o repositório, ponto, e esse cara. Então, aqui ele já vai achar. Mas no tracking aqui, vou usar o anti-framework part. E aqui também, eu acho que eu, vamos ver aqui o que esse cara está reclamando. Faltou o await aqui. Ah, é verdade, também tem aqui.

**[07:21]** Vou fazer a opção de acertos. E apenas um teste aqui que talvez eu deveria ter feito, que acabou passando, é se esse cara aqui should not be null. Should, ponto, not be null. Not be null. Beleza, vamos rodar o teste pra ver, novamente. Rodando.

---

← [Teste do Insert CastMemberRepository](../m13-infra-castmembers/f336-m13-a02-teste-do-insert-castmemberrepository.md) · [Teste do Get](../m13-infra-castmembers/f336-m13-a04-teste-do-get.md) →
