---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Entidade Cast Member"
aula: 8
titulo: "Criar a interface do gateway de castmember"
duracao: "02:58"
status: transcrita
conteudo_id: 8972
video_id: "dc1964d0-3295-476c-b901-5597c8f844ff"
temas: []
---

# Criar a interface do gateway de castmember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Entidade Cast Member](f330-m16-entidade-cast-member.md)

← [Implementando o comportamento de update do castmember](../m16-entidade-cast-member/f330-m16-a07-implementando-o-comportamento-de-update-do.md) · [Boas-vindas ao módulo de usecases de castmember](../m17-use-cases-cast-members/f330-m17-a01-boas-vindas-ao-modulo-de-usecases-de-castmember.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai implementar, ou melhor, criar a interface, que é o contrato do Cast Member Gateway, a forma como as outras pacotes, o Application e o Infrastructure vão se comunicar com o nosso Cast Member, o nosso agregado. Então, bora lá. A gente já tem aqui, temos aqui o de categoria, com tudo, e eu vou fazer o seguinte, eu vou, deixa eu só ver o negócio, eu vou copiar, na verdade, o do gênero, que ele está um pouquinho mais simples, eu vou copiar e vou colar aqui. Então, Cast Member Gateway. Ok, então temos o nosso gateway aqui, agora vou substituir tudo que é Genre para Cast Member.

**[00:56]** Vamos tirar os imports que a gente não usa. E aqui temos o Cast Member Create, ID, Delete by ID, Find by ID, passaram o Cast Member ID, o Update e o Find All. Ok, como a gente já sabe que vamos precisar dos métodos WITH, aqui do nosso Cast Member, eu acho que a gente já pode trazer eles para cá também, que é a forma como a infraestrutura vai usar para reconstruir uma entidade aqui do nosso agregado Cast Member. Então, eu vou colocar aqui em cima também esses nossos queridos métodos. Então, Public Static Cast Member WITH, e aí vai ter a implementação aqui. Então, o que a gente vai receber? Bom, basicamente, tudo isso aqui que a gente está recebendo aqui em cima, e aí a gente vai retornar New Cast Member e devolvendo todos os nossos queridos. Então, passando aqui esse cara, e passando aqui esse cara. Além disso, a gente também vai precisar de um outro, que é o Cast Member recebendo um Cast Member. Então, como fazendo um clone do Cast Member? Então, vamos colocar aqui em Member, vamos tirar aqui esses outros parâmetros, e vamos obter tudo do Cast Member. Então, ID, Name, Type,

**[02:37]** createdAt, .updatedAt. Perfeito. Então, esses são os métodos helpers que a gente vai precisar nas aulas futuras, nos outros módulos de Application e Infraestrutura. Bom, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Implementando o comportamento de update do castmember](../m16-entidade-cast-member/f330-m16-a07-implementando-o-comportamento-de-update-do.md) · [Boas-vindas ao módulo de usecases de castmember](../m17-use-cases-cast-members/f330-m17-a01-boas-vindas-ao-modulo-de-usecases-de-castmember.md) →
