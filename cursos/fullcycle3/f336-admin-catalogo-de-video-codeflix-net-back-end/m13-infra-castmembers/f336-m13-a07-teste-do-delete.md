---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Infra CastMembers"
aula: 7
titulo: "Teste do Delete"
duracao: "05:22"
status: transcrita
conteudo_id: 8954
video_id: "2e459f05-0628-454f-ae2e-dec3766a1f0f"
temas: []
---

# Teste do Delete

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Infra CastMembers](f336-m13-infra-castmembers.md)

← [Teste do Get gerando NotFound](../m13-infra-castmembers/f336-m13-a06-teste-do-get-gerando-notfound.md) · [Implementando o Delete](../m13-infra-castmembers/f336-m13-a08-implementando-o-delete.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nesta aula aqui a gente vai dar para o segmento, os nossos testes integrados referente ao repositório. E a gente vai partir para o teste do Delete. Beleza? Então vamos lá. Vou pegar aqui os nossos testes integrados aqui. Infra, repositórios. E a gente está aqui no Cache Members. A gente já fez alguns testes, os testes do Get. Vamos lá, só para a gente ver os testes. Deixa eu só tirar essa parte daqui. Ok. Acho que vou aumentar um pouquinho aqui a fonte. Para ficar legal aí no vídeo. Ok. Então aqui o que a gente fez? A gente já fez o nosso teste do Get e do Insert. Ok. E o Get que joga um exception.

**[00:48]** Então agora a gente vai partir para o Delete. Beleza? Vamos lá. Vou vir aqui. Abriu um novo carinha aqui. Bom, para testar o Delete eu vou testar esse cara aqui igual o Get. Vou pegar esse carinha aqui. Vou vir aqui. Dar o Ctrl V. E aqui vai ser um Delete simples. Delete. Vou testar o Delete apenas. Então Ok. Aqui também Delete. Belezinha. Integration. Ok. Cache Member Repository. Ok. Vou criar uma lista mesmo. Então vou pegar o terceiro ali, só para pegar o zoom. Arrange Context. Create the Context. Ok. Inseri todos. Salvei.

**[01:34]** E Repository.CacheMemberRepository. Aqui para eu estar criando o Cache Member Repository que eu criei. E aqui eu vou dar o Delete nesse cara. Delete na verdade. Delete. E o nosso Delete vai receber o Cache Member, o agregado e o Token aqui. Então o agregado que eu vou passar vai ser de fato esse carinha que a gente já pegou aqui. Ok. Esse Cache Member aqui. Vai ser esse mesmo cara que a gente vai passar aqui. Ele está dando aqui de erro. Delete.

**[02:20]** Deixa eu só ver. Cannot assign void to a implicit typed variable. Var. Ok. Repository.Delete. Só ver aqui que o Delete vai ser mesmo. Um Cache Member e um Cancellation Token. Ok. Var.ItemFromRepository. Ah tá. Verdade. O Delete não retorna. O Delete retorna void. Então aqui o que eu tenho que verificar na verdade nem vai ser se esse item está certinho. O que eu vou verificar aqui depois vai ser se ele de fato deletou. Então eu vou acabar criando um Assertion Context mesmo. Vou dar um True para preservar o que já estava.

**[03:06]** Aqui eu vou fazer Var. Items. Items in Database. Vai ser igual. Aí a gente pode usar o nosso Fixer ou nem precisa. A gente pode usar o nosso DB Context na verdade. O Assertion Context. E eu verifico os Cache Members. Don't wear no tracking. Delete. Isso mesmo. Deixa eu só trazer aqui o link. Acrediteu. E aqui nesse Items in Database o que eu farei? Eu vou verificar se agora a gente tinha 5. Então agora eu tenho que ter 4. Should have count 4. Ok. Exatamente isso aqui. O Inteligencia está bem esperto.

**[03:55]** Na verdade o Copilot está habilitado aqui também. E isso mesmo. Items in Database should not contain aquele cara que a gente acabou de excluir. Então é isso aqui que a gente quer testar aqui no Delete. Ok. Então vai ser isso. Vamos lá executar o Delete então. Teste Explorer. Vamos achar aqui o... não é o End to End ainda. É o Integration. E tem que só achar o Delete aqui. Delete Category não. Delete Genre. E cadê o nosso... Ah, na verdade vai estar no repositório. Vai ser aqui Integration Infra. Cache Member Repository. Beleza. E aqui o Delete. Então vamos lá. Vamos executar o Delete para ver como ele vai executar.

**[04:42]** Se vai dar certo ou não. Vamos lá. E falhou. O que ele falou aqui? O método ou operação não está implementado. Aqui é o Delete que de fato não está implementado ainda. A gente só implementou a interface ali. Acabou colocando vários exceptions de não ter implementado. E na próxima aula a gente parte para implementar aquele carinha. Implementar o nosso Delete aí no repositório. E verificar os nossos teste passos. Beleza? Bom, muito obrigado por estar comigo mais uma aula. E até a próxima. Abração. Valeu.

---

← [Teste do Get gerando NotFound](../m13-infra-castmembers/f336-m13-a06-teste-do-get-gerando-notfound.md) · [Implementando o Delete](../m13-infra-castmembers/f336-m13-a08-implementando-o-delete.md) →
