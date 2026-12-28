---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Use Cases CastMembers"
aula: 15
titulo: "Testando a validação de nome no UpdateCastMember"
duracao: "03:28"
status: transcrita
conteudo_id: 8896
video_id: "4625b3c2-0353-4627-af02-6122ca83c276"
temas: []
---

# Testando a validação de nome no UpdateCastMember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Use Cases CastMembers](f336-m12-use-cases-castmembers.md)

← [Testando o NotFound do UpdateCastMember](../m12-use-cases-castmembers/f336-m12-a14-testando-o-notfound-do-updatecastmember.md) · [Testando o ListCastMembers](../m12-use-cases-castmembers/f336-m12-a16-testando-o-listcastmembers.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal! Seja muito bem-vindo, muito bem-vinda a mais uma aula. Nessa aula aqui, a gente vai dar prosseguimento. A gente fez o teste aqui na última aula do nosso... do not found, né? Se ele chegava. E agora a gente vai fazer o teste também da questão do... daquela valorização do nome, né? Que a gente tem, que o nome não pode ser nulo. Vamos lá. E aqui, né? Throw when not found. Ok, mas a gente vai mudar pra... Throw when invalid name. Throw when invalid name. Ok. Repositório é a mesma coisa. A gente vai... vai manter. Na verdade, nesse caso aqui, até, a gente tem que trazer um... um carinha, né? Eu vou pegar aqui.

**[00:45]** O nosso CacheMemberExample. Throw when invalid name. Então, aqui agora eu pego o CacheMemberExample. Falo pra esse cara que ele vai retornar o nosso CacheMemberExample na hora de atualizar. Return async. Esse cara. Ok. E, bom. Input new use case. Update CacheMemberInput. Ok. Ele vai chamar o update, né? E aqui eu passo no. Esse name. No. Bom, ele vai reclamar que... eu vou fazer essa reclamação.

**[01:33]** Fica bem, né? Incoerente aqui. Mas ok. Só pra ele passar o no. Forçar o no a entrar ali. E aqui, no use case, na hora que eu executar, eu espero que ele jogue um exception. E a exception que eu espero que ele jogue vai ser a... EmptyValidationException. Pronto. QuickMessage. E a mensagem que eu espero ele receber aqui é... Name should not be empty or new. Vamos ver se é isso mesmo que vai acontecer. Vou lá e venho e rodo esse teste. Vamos ver.

**[02:22]** Boa. Passou. Inclusive eu vou até mudar a mensagem aqui pra ver se ele tá certinho, né? Passou de primeiro assim. Vamos lá. Vou fazer o teste rodar novamente. Eu achei que eu fosse errar, que algum typo ali, alguma coisa. É, de fato eu acertei a mensagem ali. Mas boa, boa. Então ok. Vamos voltar aqui. E bom, e aí esse teste. A gente verificou se quando o nome tá inválido, o agregado vai soltar esse exception. E a gente precisa que o nosso use case solte pra cima o exception aí quando o nome estiver inválido também. E é o que tá acontecendo. Então chegou aqui. Nosso teste foi bem sucedido. Então nós fechamos aí todos os casos de teste, tanto de sucesso quanto de corner case aí, caso de ILL, do nosso Update Cache Member.

**[03:14]** E agora bora pra próxima parte ali do Cache Member, as próximas aulas, que vai ser a parte da listagem, a parte ali do search. Beleza? Então bom, muito obrigado por estar comigo mais nessa aula e até a próxima. Abração. Valeu.

---

← [Testando o NotFound do UpdateCastMember](../m12-use-cases-castmembers/f336-m12-a14-testando-o-notfound-do-updatecastmember.md) · [Testando o ListCastMembers](../m12-use-cases-castmembers/f336-m12-a16-testando-o-listcastmembers.md) →
