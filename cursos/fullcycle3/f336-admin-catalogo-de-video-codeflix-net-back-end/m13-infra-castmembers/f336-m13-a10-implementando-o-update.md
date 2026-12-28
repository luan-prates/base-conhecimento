---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Infra CastMembers"
aula: 10
titulo: "Implementando o Update"
duracao: "02:02"
status: transcrita
conteudo_id: 8957
video_id: "8edec3f9-8f63-4260-8679-6ad384c2b09d"
temas: []
---

# Implementando o Update

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Infra CastMembers](f336-m13-infra-castmembers.md)

← [Teste do Update](../m13-infra-castmembers/f336-m13-a09-teste-do-update.md) · [Teste do search básico do CastMemberRepository](../m13-infra-castmembers/f336-m13-a11-teste-do-search-basico-do-castmemberrepository.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nesta aula aqui, a gente vai dar prosseguimento aí, fazendo a implementação do nosso update, ok? Então, vamos lá. O nosso, agora está até aqui, né, Cache Member Repository. A gente só vem aqui no update. Update, beleza. Então, a gente tem aqui, né, o nosso Cache Member e a gente já tem um update nesse carinha. Então, vem aqui e dá um update no agregado. E, novamente, a gente não tem o assíncrono desse cara, né? Então, eu faço um task.fromResult aqui, somente pra simular. Opa! FromResult. E passo esse carinha aqui.

**[00:50]** E aqui eu posso até transformar em uma expression e mandar aqui pra baixo. Beleza! Então, é isso o update. É isso em tese, né? Fazer um update aqui na agregação. E aqui eu dou um underline, né, só pra fazer o escape desse carinha. Vamos lá, então, esse cara. Ok, no nosso teste aqui. Em tese está tudo certinho. Vamos executar o teste pra ver? Essa aula aqui acho que vai ser bem, bem rápida até, né? Vai ser só pra gente verificar aí se está passando. E a implementação, poxa, é bem rápida, é bem tranquila, né? Vamos ver se ele atualizou mesmo. Beleza, atualizou, né? O que a gente fez aqui no teste, né? A gente acabou criando aqui o aparato que a gente precisa, né? Salvando no banco ali 5 Cache Members, pegando um deles, né? Criando aqui o novo nome, o novo tipo. Então, a gente veio aqui, deu um update nesses caras.

**[01:35]** Save Changes. Depois, a gente criou um novo DBContext, né, pra evitar qualquer cache. Buscou no banco que está em memória nesse teste aqui, né? O Cache Member que está ali na persistência. E verificou se realmente, né, o nome e o tipo haviam mudado ali. Beleza? E bom, então é isso nessa aula. Essa implementação está ok. Nas próximas aulas, a gente parte pra listagem ali, né? O Search ali, que é um pouquinho mais complicado. Beleza? Então, até lá. Abração aí. Valeu, hein?

---

← [Teste do Update](../m13-infra-castmembers/f336-m13-a09-teste-do-update.md) · [Teste do search básico do CastMemberRepository](../m13-infra-castmembers/f336-m13-a11-teste-do-search-basico-do-castmemberrepository.md) →
