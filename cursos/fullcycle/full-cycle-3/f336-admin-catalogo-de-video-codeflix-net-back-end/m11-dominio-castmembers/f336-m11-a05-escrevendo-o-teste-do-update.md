---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domínio - CastMembers"
aula: 5
titulo: "Escrevendo o teste do update"
duracao: "04:28"
status: transcrita
conteudo_id: 8851
video_id: "c7d2e1de-2fd3-4994-a150-7231ddc41bf5"
temas: []
---

# Escrevendo o teste do update

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domínio - CastMembers](f336-m11-dominio-castmembers.md)

← [Implementando a validação do Name](../m11-dominio-castmembers/f336-m11-a04-implementando-a-validacao-do-name.md) · [Implementando o update](../m11-dominio-castmembers/f336-m11-a06-implementando-o-update.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Bom, vamos lá para mais uma aula. Na última aula a gente fez aqui o nosso teste de tem que dar eu quando o nome for em válido. Está funcionando belezinha. E agora a gente vai também fazer um teste para o update. Para o update eu vou pegar algo bem parecido com o nosso teste de Student Shade. E vou criar só um teste que eu vou chamar de update mesmo. Altera os dados, tem que atualizar. E aqui eu vou chamar de update também. Update. E aqui eu vou... Este name vai ser o newName. Este aqui vai ser o newType. O que eu vou criar aqui eu já não preciso nem guardar.

**[00:45]** Então eu posso fazer um fixer.getValidName. E aqui um fixer.getRandomCastMemory. Vou só quebrar aqui para ficar melhor. Na verdade eu acho que vou quebrar assim. Ok. Então aqui é o que eu estou fazendo. Estou criando um CastMemory com um nome e um random. Só que agora este cara não faz mais parte do Act. Este cara faz parte do Arrange. Porque é onde eu estou arranjando tudo para eu fazer o Act que é o que eu quero. Eu já não preciso mais testar a data. Neste carinha aqui. DateTimeBefore. Acho até que aqui eu deixei.

**[01:30]** Não precisava aqui não. Data. Então aqui eu precisava somente do type mesmo. Beleza. Neste carinha aqui que é o nosso update. O CastMemory já não vai ser o que eu estou testando. Não é a sensação, mas sim que eu vou testar o update. Eu vou colocar aqui um validName qualquer. Um randomCastMemory qualquer. NewName e newType serão os próximos que eu farei aqui. CastMember.update Eu vou atualizar os dados internos aqui para NewName e NewType. NewName e NewType. Eu espero então que após isso o nome seja NewName e NewType.

**[02:16]** NewType. E bom, já não preciso testar o ID. Também já não preciso testar a data. Neste teste aqui eu quero testar se ele vai alterar realmente o NAME e o TYPE. E aí eu já randomizo aqui. Não preciso guardar os que eu girei para criar o meu CastMember. Inclusive eu posso até fazer isto aqui. Vamos CTRL-C neste cara. Gire na nossa fixture. E criar aqui um carinha novo que vai ser o publicCastMember. GetExampleCastMember E este cara retorna este carinha aqui para a gente.

**[03:03]** Vou vir aqui. Ele não acha que eu preciso do Entity. Então o que eu farei aqui vai ser este mesmo carinha aqui. Só que vai ser Entity. Entity. E aqui vai ser DomainEntity. Vou pegar aqui embaixo o DomainEntity. DomainEntity. Aqui na verdade já está com o DomainEntity. Belezinha. Fixture na verdade. A gente está na fixture. Não precisamos mais disso. E é isso. E aí ele vai gerar um CastMember novo aí para a gente. Então aqui no teste, só para o teste ficar um pouco mais limpo. Eu não preciso disso aqui tudo. Agora eu preciso só da fixture.getExample. fixture.getExampleCastMember Ok.

**[03:48]** Deixa eu ver se eu consigo dar um ctrl-r e r por aqui. Porque este carinha aqui. É boa. Acho que foi. Ok. E aí o update. O update não existe. Então não é preciso nem tentar. Mas vamos lá. Só para ver se é somente este mesmo erro que ele vai apontar. Isso. CastMember dos notas contém a definition of update. Não existe um update ainda. Então é isso aí que a gente vai fazer. Só que aí para ficar certinho aí. Ficar bem quebradinho as aulas. Na próxima aula a gente implementa ele. Beleza? Então na próxima aula a gente parte para a implementação. Valeu. Abração e até a próxima aula.

---

← [Implementando a validação do Name](../m11-dominio-castmembers/f336-m11-a04-implementando-a-validacao-do-name.md) · [Implementando o update](../m11-dominio-castmembers/f336-m11-a06-implementando-o-update.md) →
