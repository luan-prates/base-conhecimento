---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "TDD - Test Driven Development"
modulo: "Testando repositório"
aula: 11
titulo: "Verificando se todos os testes passam"
duracao: "02:20"
status: transcrita
conteudo_id: 15086
video_id: "a40562b9-773b-45b0-bfe1-cd420e216759"
temas: []
---

# Verificando se todos os testes passam

[Full Cycle 4.0](../../00-full-cycle-4.md) › [TDD - Test Driven Development](../f410-tdd-test-driven-development.md) › [Testando repositório](f410-m05-testando-repositorio.md)

← [Finalizando testes de BookingRepository](../m05-testando-repositorio/f410-m05-a10-finalizando-testes-de-bookingrepository.md) · [Resumo do capítulo](../m05-testando-repositorio/f410-m05-a12-resumo-do-capitulo.md) →

## Transcrição

**[00:00]** e pessoal, um ponto importante aqui, tá? nos últimos testes que eu rodei se você perceber eu tava clicando, né? dando um run ali no VS Code e o lance é que eu não tinha rodado todos os testes de novo pra ver se a gente não tinha quebrado nada e olha só que interessante npm test quando eu fui rodar todos esses testes na hora de comitar para ver se a gente não tinha quebrado nada. E olha só que interessante. NPM test. Quando eu fui rodar todos esses testes na hora de comitar aqui no repositório, ele achou uma switch de teste que falhou. E a switch de teste que ele falhou foi do property repository. E daí eu fiquei pensando, poxa, o que que quebrou no property? Na realidade, o property repository, ele tem algo aqui que pra gente é muito importante, que são os relacionamentos.

**[00:48]** Quando a gente criou o repositório de property, a gente não tinha relacionamento. Quando a gente criou o book, a gente colocou que o property precisava ter relacionamento. Então, se eu chegar aqui, ó, nos meus repositórios, aqui, ó, de property, tá? Não, não é no repositório, é no teste, né? Aqui, ó. Nesse cara aqui de teste, o que que acontece? As entidades que ele tá usando aqui é o property entity mas ele tem relação com o booking, certo? ele tem relação com o booking entity então eu vou rodar de novo o teste aqui e vamos ver se ele vai passar e falhou de novo por que que ele falhou provavelmente também?

**[01:43]** porque a gente também tem a relação provavelmente com o user. User entity também. Vamos rodar esse cara aqui de novo pra ver se esse cara vai passar. E agora passou. Então aqui é só uma observação, caso? Caso você tenha acompanhado junto ou feito qualquer coisa, galera, isso é pegadinha, sempre depois que você termina uma feature ou qualquer coisa desse tipo, rode sempre todos os testes pra garantir que tudo isso tá passando, fechou?

---

← [Finalizando testes de BookingRepository](../m05-testando-repositorio/f410-m05-a10-finalizando-testes-de-bookingrepository.md) · [Resumo do capítulo](../m05-testando-repositorio/f410-m05-a12-resumo-do-capitulo.md) →
