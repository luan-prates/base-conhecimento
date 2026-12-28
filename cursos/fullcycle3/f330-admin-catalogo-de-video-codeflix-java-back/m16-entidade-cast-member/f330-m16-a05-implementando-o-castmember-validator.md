---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Entidade Cast Member"
aula: 5
titulo: "Implementando o castmember validator"
duracao: "02:56"
status: transcrita
conteudo_id: 8969
video_id: "2e662964-b4e7-4edc-b858-0e5d17865b2b"
temas: []
---

# Implementando o castmember validator

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Entidade Cast Member](f330-m16-entidade-cast-member.md)

← [TDD das validacoes de castmember](../m16-entidade-cast-member/f330-m16-a04-tdd-das-validacoes-de-castmember.md) · [TDD do comportamento de update do castmember](../m16-entidade-cast-member/f330-m16-a06-tdd-do-comportamento-de-update-do-castmember.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e na aula de hoje a gente vai implementar de fato o nosso validator, porque na última aula a gente criou só a classe, colocamos ela já nos conformes, implementando a interface de validação, mas agora a gente vai de fato implementar as regras, a classe abstrata do validator, então agora a gente vai implementar de fato as regras de negócio, então vamos lá, o primeiro deles é o check name, esse check name a gente já fez em vários lugares, então eu vou vir aqui e vou copiar ele pra cá, e eu vou mudar apenas aqui pra castmember.getname e aí eu vou trazer também estes caras aqui e já vou aproveitar para corrigir que estes caras não deveriam ser públicos, eles deveriam ser privados, os parâmetros desta classe aqui. Beleza, então check name constraints, vamos colocar aqui check name constraints e aí a gente vai criar agora um outro, a gente vai até copiar esse nome aqui, que é o type, então check type constraints, e aqui é simplesmente if, melhor, a gente até pode assinar lá pra uma variável pra ficar um pouquinho mais legível, principalmente para os novatos na linguagem, então dis.member.gettype, e aí if type == null a gente vai colocar essa mesma variação de eu aqui, type should not be null, bacana, e aí

**[01:47]** check type constraints. Fechado, simples assim, essas são as validações, vamos rodar aqui a nossa classe pra garantir que os nossos testes estão passando, opa, um cara quebrou, name must be between 3 and 2, beleza, então vamos colocar aqui, 3 must be between 3, ok, e aonde foi que a gente está validando, deixa eu ver, must be between 3, legal, então, excelente, era só mensagem de erro que estava errada ali mesmo. Todos os nossos testes agora estão passando, estamos garantindo que estamos validando na construção do nosso objeto, então a gente garante que ele nunca vai estar inválido, também é um tema importante, assim como o do categoria que a gente fez uma validação póstuma, aqui a gente está validando logo na construção do objeto, e espero que vocês tenham gostado, vejo vocês nas próximas aulas.

---

← [TDD das validacoes de castmember](../m16-entidade-cast-member/f330-m16-a04-tdd-das-validacoes-de-castmember.md) · [TDD do comportamento de update do castmember](../m16-entidade-cast-member/f330-m16-a06-tdd-do-comportamento-de-update-do-castmember.md) →
