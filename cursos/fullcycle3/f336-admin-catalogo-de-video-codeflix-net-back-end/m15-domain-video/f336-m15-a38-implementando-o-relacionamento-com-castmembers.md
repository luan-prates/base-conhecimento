---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domain video"
aula: 38
titulo: "Implementando o relacionamento com CastMembers"
duracao: "05:46"
status: transcrita
conteudo_id: 9615
video_id: "b729fa22-df68-4c06-b35d-c4707909d442"
temas: []
---

# Implementando o relacionamento com CastMembers

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domain video](f336-m15-domain-video.md)

← [Implementando relacionamento com Genres no Video](../m15-domain-video/f336-m15-a37-implementando-relacionamento-com-genres-no-video.md) · [Introdução ao capitulo](../m16-videos-use-cases/f336-m16-a01-introducao-ao-capitulo.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Sejam muito bem-vindos, muito bem-vindos a mais uma aula. Nesta aula aqui, a gente vai dar para o segmento então, né, de fazer os relacionamentos com o Cache Member, ok? A gente já fez os relacionamentos com o Genro, então vamos lá para o Cache Member. Eu vou pegar aqui, né, igualzinho a gente tem com o Add Genro, vai ser o Add Cache Member. Vamos lá, trazer esse cara para cá. Aqui vai ser o Add Cache Member. Add Cache Member. Ok, Add Cache Member. Vai ser igual, porém aqui, em vez de Add Genro, Add Cache Member. Add Cache Member, ok? E aí, eu preciso verificar os Cache Members, ok? Cache Members. Ok, e aqui Cache Members também.

**[00:47]** Bom, belezinha, já sabemos aqui que não vai estar rodando, né? Está aqui, mas não vai nem buildar. Ok, então vamos lá. Vamos adicionar esse cara, Generate Add Cache Member. Gerou, aqui no Add Cache Member, a gente vai tirar esse cara daqui. Vou vir aqui, fazer o nosso CacheMembers.add. E aí, coloco aqui, né, o nosso, por enquanto, é exemplo ID, mas a gente já vai renomear esse cara para CacheMemberID, ok? CacheMembers.add, a gente vai criar agora. Vamos lá em cima. Cadê? Aqui, logo após o Generous.

**[01:34]** Private List, né, com o GID aqui. CacheMembers, esse cara, por enquanto, é NULL. E vou fazer ele, né, com o RegionOnlyList. De ID, né, de GID. E vamos lá, então, aqui agora, CacheMembers, que vai, né, só eu trazer o nosso CacheMembers ali. As RegionOnlyList, as RegionOnly, ok. Belezinha? E aqui, né, a gente também vai iniciar. CacheMembers, igual a NULL, iniciando esse cara. E ok, agora então, em tese, né, a gente chama esse cara aqui, é pra passar. Vamos ver.

**[02:30]** Opa, belezinha, passando então, tudo aqui passando, 100%. Vamos então partir, né, pra nosso próximo cara. Nosso próximo teste aí vai ser o RemoveCacheMember, então. Vou trazer igual aqui. E aí, novamente, né, fazer dois examples. Exemple 1, Exemple 2. Na verdade, vamos lá primeiro, né, mudar o nome aqui, então. RemoveCacheMember e RemoveCacheMember, ok. Então aqui, em vez de AddCacheMember, na verdade, é, na verdade vai ser AddCacheMember, sim. Porém, agora vai ser no Arrange. Eu vou adicionar dois CacheMembers aqui. AddCacheMember, Exemple 1, Exemple 2. E aqui eu vou chamar o VerdeVideo.RemoveCacheMember.

**[03:21]** E aqui eu vou passar, né, o nosso exemplo aí de 2. Que foi o segundo que a gente adicionou. Vou passar ele aqui. E aí, ao final, né, tem que ter um só e ter somente o primeiro, ok. Vamos lá, nosso teste não vai nem rodar. Cadê o teste? Tá aqui. Não vai nem rodar, né. Conforme esperado. Vamos então implementar esse cara. Vem aqui, GenerateCacheMember. Vamos lá nele. Remove esses carinhas aqui. E aqui vai ser CacheMember.RemoveExample2. Porém, não vai ser Exemple 2, né. Vai ser CacheMemberId. Boa. Vamos voltar lá. Ver se esse carinha tá passando. Vem aqui, RemoveCacheMember. E vamos ver. Tchan, tchan, tchan.

**[04:11]** Ok, RemoveCacheMember passando também. Agora então, vou pegar esse cara. E vamos fazer o RemoveAllCacheMembers. RemoveAllCacheMembers. AddCacheMember. Agora, na verdade, eu adiciono os dois mesmo. E aqui eu dou um RemoveAllCacheMembers. Sem parâmetro. E ao final aqui, não é pra ter ninguém. Então é pra dar zero. Opa, zero. E vamos nacar esse cara. Bom, novamente, né. Só pra gente não perder o costume aqui. Primeiro o Red, que quer quebrar o teste. Vamos lá, vai quebrar. Ok, quebrou. Vamos lá então. Implementar esse cara. Gerar esse cara. Ok, vamos lá nele. E aqui então, a gente pode só trazer o CacheMembers.

**[04:59]** E re-instanciar ele aqui. Agora é pra passar. Vamos ver. Acho que ainda tá passando o teste. Ainda tá rodando o teste aqui. Na verdade era esse, né. RemoveAllCacheMembers. Mas eu acho que é o que tá rodando mesmo. Opa, passou. Vamos rodar todos os testes do vídeo aqui, só pra garantir. Passou, passou. Bom, tudo passando. Então, perfeitinho, belezinha. Bom, os relacionamentos aí da nossa entidade de rede de gravação vídeo já estão feitos. Beleza? E bom, nas próximas aulas a gente vai dando procedimentos então. Muito obrigado por estar comigo mais uma aula. E até a próxima. Valeu, abração.

---

← [Implementando relacionamento com Genres no Video](../m15-domain-video/f336-m15-a37-implementando-relacionamento-com-genres-no-video.md) · [Introdução ao capitulo](../m16-videos-use-cases/f336-m16-a01-introducao-ao-capitulo.md) →
