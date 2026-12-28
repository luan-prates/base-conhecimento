---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Infra CastMembers"
aula: 8
titulo: "Implementando o Delete"
duracao: "04:21"
status: transcrita
conteudo_id: 8955
video_id: "74fe9adc-1bc5-4241-b34b-ccadd024341e"
temas: []
---

# Implementando o Delete

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Infra CastMembers](f336-m13-infra-castmembers.md)

← [Teste do Delete](../m13-infra-castmembers/f336-m13-a07-teste-do-delete.md) · [Teste do Update](../m13-infra-castmembers/f336-m13-a09-teste-do-update.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo a mais uma aula, e nessa aula a gente vai partir para a implementação do nosso delete, ok? Então vamos lá, é só a gente pegar o nosso DataEntryFrameworkRepositories e o nosso CacheMemberRepositories, ok? Então tá aqui né, o nosso delete, beleza. Como que a gente vai fazer esse delete? Eu recebo um agregado e um cancellation token. Então o que eu preciso aqui, eu nem vou precisar de corpo nesse método, vai ser só eu mandar o nosso await, e aqui vai por consequência ter que ser assíncrono, assíncrono, ok? E aqui a gente pode fazer o seguinte, a gente vai pegar o nosso CacheMembers, CacheMembers, ponto, remove, async, deixa eu ver aqui, na verdade é remove né, esse carinha aqui não vai ter o async não. Então, bom, pra ele manter assíncrono, eu posso fazer o seguinte, task.promiseHunt, na verdade eu acho que esse cara vai retornar um task né, vamos ver, e aqui o nosso remove vai receber o agregado e o cancellation token, deixa eu só ver aqui o que ele tá reclamando, Microsoft.EntryProvidesAccess, BeginTracking, o que que ele tá, na verdade ele tá só me falando, ele não tá falando o erro, ah tá, noOverloadMethod, remove takes two arguments, ah claro né, ele não é, então a gente tem que ter o cancellation token aqui, mas a gente mantém a assinatura

**[01:44]** somente pra gente acabar né, porque pode ser que a gente vai implementar com outra fonte de dados que a gente utilize asyncron de fato e precise do cancellation token, ok? O promiseHunt, deixa eu ver se ele recebe o cancellation token aqui, não, não recebe, então ok, então aqui mesmo né, a gente tem o remove, a gente não tem né, um asyncron do remove, então a gente implementa assim mesmo, um task.promiseHunt aqui e belezinha, vamos só ver aqui o agregado né, e ok. Vamos ver então se o nosso teste agora vai passar, teste explorer, nosso teste do delete, vamos rodar, vai lá, vai começar a rodar, vamos ver então se tá tudo certo, bom, testmembers né, a gente removeu, é isso, remove aqui, ah tá, na verdade acabou aqui, ele vai reclamar né, mas encontrou o cinco, porque acaba que no nosso teste faltou um pequeno item aqui né, faltou eu fazer o seguinte, pegar esse dbContext aqui, vou só tirar ele daqui porque eu vou precisar realmente dele agora, e esse vai ser o actdbContext também aqui, var actdbContext vai ser igual a esse cara né, ele é o nosso dbContext do act, testmembers, create dbContext, esse cara aqui então, vai ser o nosso actdbContext, belezinha, e aqui embaixo,

**[03:25]** depois do delete, eu vou ter que dar o actdbContext.saveChanges, pode ser async, saveChangesAsync, e aqui eu dou um await. Então agora ele realmente né, pra ele salvar, que no nosso caso aqui a gente vai acabar dando um UnitOfWorks né, pra ele de fato salvar as alterações aí, então vamos dar de novo o nosso teste aqui, opa, vamos rodar, faltou apenas dentro desse saveChanges aí, então agora é pra dar certinho, vamos ver, e tá lá, tá passando, beleza, então o nosso delete é isso, não tem muito mais que isso né, o nosso delete não precisa de verificação, é pegar ali um agregado e remover da nossa persistência ali né, da nossa gaveta ali de agregações digamos assim, beleza, bom espero que você tenha gostado aí dessa aula e até a próxima, abração, valeu!

---

← [Teste do Delete](../m13-infra-castmembers/f336-m13-a07-teste-do-delete.md) · [Teste do Update](../m13-infra-castmembers/f336-m13-a09-teste-do-update.md) →
